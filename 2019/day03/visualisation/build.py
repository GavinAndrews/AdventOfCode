"""Build crossed-wires.html: the two wires drawn from the central port, every crossing, the nearest by Manhattan distance and the
one the wires reach in fewest steps.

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
SCRIPT = os.path.join(DAY_DIR, "day03.py")


def solve(input_path):
    """Run day03.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "crossed-wires.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Runs day03.py's Grid on each pair of wires and hands the page the crossings it found: for
# each, the combined steps (Grid.intersections) and the Manhattan distance. The page draws the
# wires from their own text.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    lines = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    near = fns["solve"](lines, 1)
    # solve() keeps its Grid to itself; build one the same way to read the crossings
    grid = fns["Grid"]()
    for n, w in enumerate(lines, 1):
        x = y = step = 0
        for move in w.split(","):
            move = move.strip()
            dx, dy = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}[move[0]]
            for _ in range(int(move[1:])):
                step += 1
                x, y = x + dx, y + dy
                grid.add(n, fns["Point"](x, y), step)
    grid.compute()
    crossings = [[p.x, p.y, s] for p, s in grid.intersections.items()]
    steps = fns["solve"](lines, 2)
    assert min(abs(x) + abs(y) for x, y, _ in crossings) == near and min(s for *_, s in crossings) == steps
    return {"wires": [w.split(",") for w in lines], "crossings": crossings, "answers": [near, steps]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "example3": dataset("test3.txt"),
        "input": dataset("input.txt")}
assert data["example"]["answers"] == [6, 30]
assert data["input"]["answers"] == [529, 20386], data["input"]["answers"]
print({k: (v["answers"], len(v["crossings"])) for k, v in data.items()})
write(data)
