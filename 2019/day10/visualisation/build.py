"""Build monitoring-station.html: the asteroid field, what the best station can see, and the order the giant laser vaporises the rest.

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
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "monitoring-station.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day10.py's part1() (the best station and how many it sees) and part2() (the order the
# laser vaporises the asteroids in) for every example and the input.
import sys

sys.path.insert(0, DAY_DIR)  # day10.py imports sightlines.py from its own folder
fns = runpy.run_path(SCRIPT)
from sightlines import along_an_angle


def dataset(name):
    path = os.path.join(DAY_DIR, name)
    rows = [l.strip() for l in open(path) if l.strip()]
    ast = [(x, y) for y, r in enumerate(rows) for x, c in enumerate(r) if c == "#"]
    x, y, seen = fns["part1"](path)
    occupied = set(ast)
    visible = [[a, b] for a, b in ast if (a, b) != (x, y) and
               [p for p in along_an_angle(x, y, a, b) if p in occupied] == [(a, b)]]
    assert len(visible) == seen
    order = fns["part2"](path, x, y)
    return {"rows": rows, "station": [x, y], "seen": seen, "visible": visible,
            "order": [list(p) for p in order],
            "answers": [seen, order[199][0] * 100 + order[199][1] if len(order) >= 200 else None]}


data = {k: dataset(f) for k, f in [("example", "test.txt"), ("example2", "test2.txt"), ("example3", "test3.txt"),
                                   ("example4", "test4.txt"), ("example5", "test5.txt"), ("example6", "test6.txt"),
                                   ("input", "input.txt")]}
assert data["example5"]["answers"] == [210, 802], data["example5"]["answers"]
assert data["input"]["answers"] == [276, 1321], data["input"]["answers"]
print({k: (v["station"], v["answers"]) for k, v in data.items()})
write(data)
