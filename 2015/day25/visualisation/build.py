"""Build let-it-snow.html: the code grid filling diagonal by diagonal, where the target falls on it, and the repeated squaring
that reaches it.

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
SCRIPT = os.path.join(DAY_DIR, "day25.py")


def solve(input_path):
    """Run day25.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "let-it-snow.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
index_of, code_at, FIRST, FACTOR, MOD = sol["index_of"], sol["code_at"], sol["FIRST"], sol["FACTOR"], sol["MOD"]


def ladder(n):
    # Square-and-multiply for FACTOR^(n-1) mod MOD, reading the exponent's bits from the top:
    # each step squares, and multiplies by FACTOR when the bit is 1.
    e, acc, steps = n - 1, 1, []
    for bit in bin(e)[2:]:
        acc = acc * acc % MOD
        if bit == "1":
            acc = acc * FACTOR % MOD
        steps.append([bit, acc])
    return steps


def dataset(row, col, label, table=None):
    n = index_of(row, col)
    steps = ladder(n)
    assert steps[-1][1] == pow(FACTOR, n - 1, MOD)
    return {"label": label, "row": row, "col": col, "n": n, "steps": steps, "answer": code_at(row, col),
            "table": table}


table = sol["read_table"](os.path.join(DAY_DIR, "test.txt"))
grid = [[table[(r, c)] for c in range(1, 7)] for r in range(1, 7)]
data = {"example": dataset(6, 6, "Example: row 6, column 6", grid)}
r, c = sol["read_target"](os.path.join(DAY_DIR, "input.txt"))
data["input"] = dataset(r, c, f"Your input: row {r}, column {c}")
assert data["example"]["answer"] == 27995004 and data["input"]["answer"] == 2650453
write(data)
