"""Build memory-maneuver.html: the licence tree as an icicle: every node's metadata, and which nodes feed the root's value, and how
many times.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day08.py")


def solve(input_path):
    """Run day08.py on input_path (it reads input.txt from the current directory).
    Returns its global names and its printed answers."""
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(input_path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ns = runpy.run_path(SCRIPT)
        finally:
            os.chdir(old)
    lines = out.getvalue().splitlines()
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "memory-maneuver.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Walks the numbers the same way day08.py's read() does to get the tree's shape, checks the
# totals against read(), and works out how many times each node's value counts in the root's.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    numbers = fns["read_numbers"](os.path.join(DAY_DIR, name))
    nodes = []  # [parent, depth, metadata, value]

    def walk(i, parent, depth):
        me = len(nodes)
        nodes.append([parent, depth, [], 0, []])
        nc, nm = numbers[i], numbers[i + 1]
        i += 2
        for _ in range(nc):
            child = len(nodes)
            nodes[me][4].append(child)
            i = walk(i, me, depth + 1)
        meta = numbers[i:i + nm]
        nodes[me][2] = meta
        kids = nodes[me][4]
        nodes[me][3] = sum(nodes[kids[k - 1]][3] for k in meta if 1 <= k <= len(kids)) if kids else sum(meta)
        return i + nm

    walk(0, -1, 0)
    _, total, root = fns["read"](numbers)
    assert total == sum(sum(n[2]) for n in nodes) and root == nodes[0][3]
    weight = [0] * len(nodes)
    weight[0] = 1
    for i, n in enumerate(nodes):  # parents come before children
        if n[4] and weight[i]:
            for k in n[2]:
                if 1 <= k <= len(n[4]):
                    weight[n[4][k - 1]] += weight[i]
    assert sum(weight[i] * sum(n[2]) for i, n in enumerate(nodes) if not n[4]) == root
    return {"nodes": [[n[0], n[2], n[3]] for n in nodes], "weight": weight, "answers": [total, root]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [138, 66] and data["input"]["answers"] == [42501, 30857]
print({k: (v["answers"], len(v["nodes"]), max(n[1] and len(n[1]) or 0 for n in v["nodes"])) for k, v in data.items()})
write(data)
