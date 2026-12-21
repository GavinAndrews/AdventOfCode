"""Build tractor-beam.html: the tractor beam's 50x50 corner, and the wedge down to the first 100x100 square that fits, from
day19.py's own queries to the drone program.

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
SCRIPT = os.path.join(DAY_DIR, "day19.py")


def solve(input_path):
    """Run day19.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "tractor-beam.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


fns = runpy.run_path(SCRIPT)
memory = fns["build_memory"](os.path.join(DAY_DIR, "input.txt"))
in_beam = fns["in_beam"]

grid = ["".join("#" if in_beam(memory, x, y) else "." for x in range(50)) for y in range(50)]

# count the drone runs that part 2 makes, by wrapping in_beam in day19.py's own namespace
calls = [0]
fn = fns["closest_square"]
def counted(m, x, y, _real=in_beam):
    calls[0] += 1
    return _real(m, x, y)
fn.__globals__["in_beam"] = counted
sx, sy = fn(memory)
fn.__globals__["in_beam"] = in_beam

# the wedge, row by row, down to the square's bottom: both edges only move right
edges, lo, hi = [], 0, 0
for y in range(sy + 100):
    x = lo
    while x <= 10 * (y + 1) and not in_beam(memory, x, y):
        x += 1
    if x > 10 * (y + 1):
        edges.append(None)
        continue
    lo = x
    hi = max(hi, x)
    while in_beam(memory, hi + 1, y):
        hi += 1
    edges.append([lo, hi])

answers = [sum(r.count("#") for r in grid), sx * 10000 + sy]
assert answers == [152, 10730411], answers
print("input", answers, "square at", sx, sy, calls[0], "drone runs")
write({"input": {"grid": grid, "edges": edges, "square": [sx, sy], "calls": calls[0], "answers": answers}})
