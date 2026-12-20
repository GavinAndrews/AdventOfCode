"""Build filesystem.html for 2022 Day 7.

day07.py builds the tree with treelib, which is not installed here, so this
rebuilds it afresh and checks the answers recorded in day07.txt and the
example's 95437 and 24933642:

1. Replay the terminal: `cd x` goes down, `cd ..` goes up, `cd /` to the root;
   in an `ls` listing a number is a file's size and `dir x` a subdirectory.
2. A directory's total size is its own files plus its subdirectories' totals.
3. Part 1 adds the totals of every directory of at most 100,000.
4. Part 2: the disk holds 70,000,000 and the update needs 30,000,000 free.
   Free = 70,000,000 - used, so the smallest directory with a total of at
   least 30,000,000 - free is the one to delete.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def dataset(path):
    dirs = [{"name": "/", "parent": -1, "files": 0, "nfiles": 0}]
    index = {("/",): 0}
    cwd = ("/",)
    for line in open(path):  # step 1
        p = line.split()
        if not p:
            continue
        if p[0] == "$" and p[1] == "cd":
            cwd = ("/",) if p[2] == "/" else cwd[:-1] if p[2] == ".." else cwd + (p[2],)
        elif p[0] == "dir":
            key = cwd + (p[1],)
            if key not in index:
                index[key] = len(dirs)
                dirs.append({"name": p[1], "parent": index[cwd], "files": 0, "nfiles": 0})
        elif p[0].isdigit():
            dirs[index[cwd]]["files"] += int(p[0])
            dirs[index[cwd]]["nfiles"] += 1
    for d in dirs:
        d["total"] = d["files"]
    for i in range(len(dirs) - 1, 0, -1):  # step 2: children always come after their parent
        dirs[dirs[i]["parent"]]["total"] += dirs[i]["total"]
    p1 = sum(d["total"] for d in dirs if d["total"] <= 100000)  # step 3
    need = 30000000 - (70000000 - dirs[0]["total"])  # step 4
    victim = min((d["total"], i) for i, d in enumerate(dirs) if d["total"] >= need)
    return {"dirs": dirs, "need": need, "victim": victim[1], "answers": [p1, victim[0]]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day07.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [95437, 24933642], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], len(inp["dirs"]), "dirs")

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "filesystem.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
