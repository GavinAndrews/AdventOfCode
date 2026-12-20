"""Build calorie-counting.html: run ../day01.py on the example and on the real input and inject each elf's snacks with its two
printed answers. The page totals every elf, ranks them and checks the top one and the top three.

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
    out = os.path.join(HERE, "calorie-counting.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re


def dataset(name, path, want=None):
    ns, printed = solve(path)
    got = [int(x) for x in printed["lines"][-2:]]
    if want:
        assert got == want, (name, got)
    print(name, got)
    return {"name": name, "elves": ns["sets"], "answers": got}


# test.txt here holds 2021 Day 1's example, so take this day's from the puzzle text (lines 14-27).
import tempfile
puzzle = open(os.path.join(DAY_DIR, "day01.txt"), encoding="utf-8").read().splitlines()
with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
    f.write("\n".join(puzzle[13:27]) + "\n")
ex = dataset("example", f.name, [24000, 45000])
os.unlink(f.name)
inp = dataset("input", os.path.join(DAY_DIR, "input.txt"))
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day01.txt"), encoding="utf-8").read())]
assert inp["answers"] == recorded, (inp["answers"], recorded)
write({"example": ex, "input": inp})
