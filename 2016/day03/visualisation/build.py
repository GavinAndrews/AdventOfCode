"""Build squares-with-three-sides.html: every triangle placed by its shape, with the line that separates possible triangles from impossible
ones, read by rows and by columns.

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
    out = os.path.join(HERE, "squares-with-three-sides.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day3.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: three sides make a triangle when the longest is shorter than the other two together. Part 1
# reads each row as a triangle; part 2 reads down the columns, three rows at a time.
def read_rows(name):
    return [list(map(int, l.split())) for l in open(os.path.join(DAY_DIR, name)) if l.strip()]


def by_columns(rows):
    return [[rows[r + i][c] for i in range(3)] for r in range(0, len(rows), 3) for c in range(3)]


def valid(t):
    a, b, c = sorted(t)
    return a + b > c


def dataset(name, label):
    rows = read_rows(name)
    p2 = by_columns(rows) if len(rows) % 3 == 0 else None
    return {"label": label, "p1": rows, "p2": p2,
            "answers": [sum(map(valid, rows)), None if p2 is None else sum(map(valid, p2))]}


data = {"example": dataset("test.txt", "Example: 5 10 25"), "example2": dataset("test2.txt", "Example: by columns"),
        "input": dataset("input.txt", "Your input")}
assert data["example"]["answers"][0] == 0 and data["example2"]["answers"][1] == 6
assert data["input"]["answers"] == [983, 1836]
write(data)
