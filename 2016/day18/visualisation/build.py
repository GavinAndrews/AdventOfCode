"""Build like-a-rogue.html: the rows of traps growing down the room (rule 90's triangles), and the safe tiles in every block of
rows.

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
SCRIPT = os.path.join(DAY_DIR, "day18.py")


def solve(input_path):
    """Run day18.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "like-a-rogue.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day18.py's read_row() and safe_tiles(); the trace hook gives every row as an int. The page gets
# the first rows as hex, and the safe count over all of part 2 in blocks of 1,000 rows.


def dataset(name, rows, label, keep=1200, block=None):
    first = fns["read_row"](os.path.join(DAY_DIR, name))
    width = len(first)
    kept, blocks, acc = [], [], [0, 0]

    def trace(row):
        if len(kept) < keep:
            kept.append(format(row, "x"))
        if block:
            acc[0] += width - row.bit_count()
            acc[1] += 1
            if acc[1] == block:
                blocks.append(acc[0])
                acc[0] = acc[1] = 0

    total = fns["safe_tiles"](first, rows, trace)
    return {"label": label, "width": width, "rows": rows, "kept": kept, "blocks": blocks, "block": block,
            "answers": [fns["safe_tiles"](first, 40) if rows > 40 else total, total]}


fns = runpy.run_path(SCRIPT)
data = {"example": dataset("test.txt", 3, "Example 1: 3 rows"), "example2": dataset("test2.txt", 10, "Example 2: 10 rows"),
        "input": dataset("input.txt", 400_000, "Your input", block=1000)}
assert data["example"]["answers"][1] == 6 and data["example2"]["answers"][1] == 38
assert data["input"]["answers"] == [1951, 20002936]
write(data)
