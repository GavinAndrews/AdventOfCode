"""Build corruption-checksum.html: the spreadsheet with each row's smallest and largest values, or its one evenly dividing pair.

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
SCRIPT = os.path.join(DAY_DIR, "day02.py")


def solve(input_path):
    """Run day02.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "corruption-checksum.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day2.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: part 1 adds up each row's largest minus smallest; part 2 finds the one pair in each row
# where one value divides the other and adds up the quotients. The answers are checked against
# Day2Test.kt's expected values. (Day2.kt splits on tabs and expects a square grid; the examples
# are space-separated and ragged, so this splits on any whitespace.)


def pair(row):
    for a in row:
        for b in row:
            if a != b and a % b == 0:
                return [row.index(a), row.index(b)], a // b
    return None  # only in the part 1 example, which part 2 never meets


def dataset(name):
    rows = [[int(x) for x in l.split()] for l in open(os.path.join(DAY_DIR, name)).read().splitlines() if l.strip()]
    p1 = [[r.index(min(r)), r.index(max(r)), max(r) - min(r)] for r in rows]
    p2 = [pair(r) for r in rows]
    return {"rows": rows, "p1": p1, "p2": [[*p[0], p[1]] if p else None for p in p2],
            "answers": [sum(x[2] for x in p1), sum(p[1] for p in p2) if all(p2) else None]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 18 and data["example2"]["answers"][1] == 9
assert data["input"]["answers"] == [47623, 312]
write(data)
