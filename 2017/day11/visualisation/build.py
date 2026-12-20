"""Build hex-ed.html: the child process's path across the hex grid, how far away it ends, and the furthest it ever got.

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
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "hex-ed.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day11.py's read_moves() and walk(); walk()'s trace hook gives the cube coordinates after every step.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    path = [[0, 0, 0]]
    ans = fns["walk"](fns["read_moves"](os.path.join(DAY_DIR, name)), lambda x, y, z: path.append([x, y, z]))
    return {"path": path, "answers": list(ans)}


data = {f"example{i}" if i > 1 else "example": dataset(f"test{i if i > 1 else ''}.txt") for i in range(1, 5)}
data["input"] = dataset("input.txt")
assert [data[k]["answers"][0] for k in ("example", "example2", "example3", "example4")] == [3, 0, 2, 3] and data["input"]["answers"] == [808, 1556]
write(data)
