"""Build chocolate-charts.html: the recipe scoreboard growing as the two elves combine their scores and move on, with the windows
for both answers.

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
SCRIPT = os.path.join(DAY_DIR, "day14.py")


def solve(input_path):
    """Run day14.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "chocolate-charts.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day14.py's step() to grow the scoreboard (recording both elves' positions for the
# examples), and part1()/part2() for the answers. The input's board runs to 20 million
# recipes, so only its start, the windows round both answers and the digit counts go in.
fns = runpy.run_path(SCRIPT)
step = fns["step"]


def board(upto):
    scores, i, j = [3, 7], 0, 1
    pos = [[i, j, 2]]
    while len(scores) < upto:
        i, j = step(scores, i, j)
        pos.append([i, j, len(scores)])
    return scores, pos


def example(n, after):
    pattern = after[:5]
    p1, p2 = fns["part1"](n), fns["part2"](pattern)
    assert (p1, p2) == (after, n)
    scores, pos = board(n + 10)
    return {"n": n, "pattern": pattern, "scores": "".join(map(str, scores)), "pos": pos, "answers": [p1, p2]}


data = {}
for k, (n, after) in zip(["example", "example2", "example3", "example4"],
                         [(9, "5158916779"), (5, "0124515891"), (18, "9251071085"), (2018, "5941429882")]):
    data[k] = example(n, after)

seed = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
n = int(seed)
p1, p2 = fns["part1"](n), fns["part2"](seed)
scores, _ = board(p2 + len(seed) + 1)
s = "".join(map(str, scores))
assert s[n:n + 10] == p1 and s[p2:p2 + len(seed)] == seed and s.find(seed) == p2
data["input"] = {"n": n, "pattern": seed, "start": s[:240], "w1": [n - 30, s[n - 30:n + 40]], "w2": [p2 - 30, s[p2 - 30:p2 + len(seed) + 34]],
                 "length": len(s), "digits": [s.count(str(d)) for d in range(10)], "answers": [p1, p2]}
assert data["input"]["answers"] == ["5992684592", 20181148]
print({k: (v["answers"], len(v.get("pos", []))) for k, v in data.items()})
write(data)
