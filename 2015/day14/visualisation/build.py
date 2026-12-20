"""Build reindeer-olympics.html: the reindeer race second by second: distances, who leads, and the points.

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
    out = os.path.join(HERE, "reindeer-olympics.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
read_reindeer, part1, points_after = sol["read_reindeer"], sol["part1"], sol["points_after"]


def dataset(path, race, label):
    r = read_reindeer(path)
    return {"label": label, "race": race, "reindeer": [list(x) for x in r], "far": part1(r, race), "points": points_after(r, race)}


data = {"example": dataset(os.path.join(DAY_DIR, "test.txt"), 1000, "Example: 1,000 seconds"),
        "input": dataset(os.path.join(DAY_DIR, "input.txt"), 2503, "Your reindeer: 2,503 seconds")}
assert data["example"]["far"] == 1120 and data["example"]["points"] == [312, 689]
assert data["input"]["far"] == 2696 and max(data["input"]["points"]) == 1084
write(data)
