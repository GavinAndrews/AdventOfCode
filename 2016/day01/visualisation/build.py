"""Build no-time-for-a-taxicab.html: the walk through the city block by block, how far it ends from the start, and the first block
visited twice.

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
SCRIPT = os.path.join(DAY_DIR, "day01.py")


def solve(input_path):
    """Run day01.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "no-time-for-a-taxicab.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day1.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: face north at (0, 0); each instruction turns left or right and walks that many blocks.
# Part 1 is the taxicab distance of the end; part 2 walks one block at a time and stops at the first
# block visited twice.
def read_steps(name):
    return [(s[0], int(s[1:])) for s in open(os.path.join(DAY_DIR, name)).read().replace(" ", "").strip().split(",")]


def walk(steps):
    x = y = 0
    d = 0  # 0 north, 1 east, 2 south, 3 west
    path, corners, seen, twice = [[0, 0]], [0], {(0, 0)}, None
    for turn, n in steps:
        d = (d + (1 if turn == "R" else -1)) % 4
        dx, dy = [(0, 1), (1, 0), (0, -1), (-1, 0)][d]
        for _ in range(n):
            x, y = x + dx, y + dy
            path.append([x, y])
            if (x, y) in seen and twice is None:
                twice = len(path) - 1
            seen.add((x, y))
        corners.append(len(path) - 1)
    return path, corners, twice


def dataset(name, label):
    steps = read_steps(name)
    path, corners, twice = walk(steps)
    end = path[-1]
    return {"label": label, "steps": [f"{t}{n}" for t, n in steps], "path": path, "corners": corners, "twice": twice,
            "answers": [abs(end[0]) + abs(end[1]), None if twice is None else abs(path[twice][0]) + abs(path[twice][1])]}


for s, want in (("R2, L3", 5), ("R2, R2, R2", 2)):
    p, _, _ = walk([(t[0], int(t[1:])) for t in s.replace(" ", "").split(",")])
    assert abs(p[-1][0]) + abs(p[-1][1]) == want
data = {"example": dataset("test.txt", "Example: part 1"), "example2": dataset("test2.txt", "Example: part 2"),
        "input": dataset("input.txt", "Your input")}
assert data["example"]["answers"][0] == 12 and data["example2"]["answers"][1] == 4
assert data["input"]["answers"] == [161, 110]
write(data)
