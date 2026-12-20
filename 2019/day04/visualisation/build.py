"""Build secure-container.html: the password rules as a funnel, every candidate in the range by its pattern of repeated digits, and
a box to check any number.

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
SCRIPT = os.path.join(DAY_DIR, "day04.py")


def solve(input_path):
    """Run day04.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "secure-container.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The page applies the rules itself to every six-digit number with digits that never decrease
# (only 5,005 of them); this hands it the ranges, day04.py's answers and its verdicts on the
# puzzle's six example passwords. The "example" is the whole six-digit range: no puzzle input.
import contextlib, io

fns = runpy.run_path(SCRIPT)
valid = fns["valid"]
examples = [[n, valid(n), valid(n, 2)] for n in (111111, 223450, 123789, 112233, 123444, 111122)]


def count(lo, hi, part):
    return sum(valid(n, part) for n in range(lo, hi + 1))


low, high = map(int, open(os.path.join(DAY_DIR, "input.txt")).read().strip().split("-"))
cwd = os.getcwd()
os.chdir(DAY_DIR)
answers = [fns["part"](1), fns["part"](2)]
os.chdir(cwd)
assert answers == [count(low, high, 1), count(low, high, 2)] == [889, 589], answers
whole = [count(100000, 999999, 1), count(100000, 999999, 2)]
print(answers, whole)
write({"examples": examples,
       "example": {"low": 100000, "high": 999999, "answers": whole},
       "input": {"low": low, "high": high, "answers": answers}})
