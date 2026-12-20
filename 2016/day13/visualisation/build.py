"""Build a-maze-of-twisty-little-cubicles.html: the office maze the formula draws, the shortest path to the target, and every cubicle within 50
steps.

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
SCRIPT = os.path.join(DAY_DIR, "day13.py")


def solve(input_path):
    """Run day13.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "a-maze-of-twisty-little-cubicles.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day13.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: (x, y) is open when x*x + 3x + 2xy + y + y*y + favourite has an even number of 1 bits; a
# breadth-first search from (1, 1) gives the fewest steps to the target (part 1) and the number of
# cubicles reachable in at most 50 steps (part 2). The answers are checked against the Kotlin's.
from collections import deque


def open_(x, y, fav):
    return x >= 0 and y >= 0 and bin(x * x + 3 * x + 2 * x * y + y + y * y + fav).count("1") % 2 == 0


def dataset(fav, target, W, H, label):
    dist, par, q = {(1, 1): 0}, {(1, 1): None}, deque([(1, 1)])
    while q:
        x, y = q.popleft()
        if dist[(x, y)] >= 120:
            continue
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n not in dist and open_(*n, fav):
                dist[n] = dist[(x, y)] + 1
                par[n] = (x, y)
                q.append(n)
    path, p = [], target
    while p:
        path.append(list(p))
        p = par[p]
    grid = ["".join("." if open_(x, y, fav) else "#" for x in range(W)) for y in range(H)]
    d = [[dist.get((x, y), -1) for x in range(W)] for y in range(H)]
    return {"label": label, "fav": fav, "target": list(target), "grid": grid, "dist": d, "path": path[::-1],
            "answers": [dist[target], sum(1 for v in dist.values() if v <= 50)]}


fav = int(open(os.path.join(DAY_DIR, "input.txt")).read())
ex = int(open(os.path.join(DAY_DIR, "test.txt")).read())
data = {"example": dataset(ex, (7, 4), 10, 7, "Example"), "input": dataset(fav, (31, 39), 48, 48, "Your input")}
data["example"]["answers"][1] = None  # the example only has part 1
assert data["example"]["answers"][0] == 11 and data["input"]["answers"] == [82, 138]
write(data)
