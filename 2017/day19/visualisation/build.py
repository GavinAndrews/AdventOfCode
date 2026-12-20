"""Build a-series-of-tubes.html: the packet following the tubes, letter by letter, to the end of the path.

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
    out = os.path.join(HERE, "a-series-of-tubes.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day19.py's read_grid() and follow(); follow()'s trace hook records every cell the packet visits.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    grid = fns["read_grid"](os.path.join(DAY_DIR, name))
    path = []
    letters, steps = fns["follow"](grid, lambda r, c: path.append([r, c]))
    assert len(path) == steps
    w = max(map(len, grid))
    return {"grid": [row.ljust(w) for row in grid], "path": path, "answers": [letters, steps]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == ["ABCDEF", 38] and data["input"]["answers"] == ["ITSZCJNMUO", 17420]
write(data)
