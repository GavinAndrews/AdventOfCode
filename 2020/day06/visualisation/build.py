"""Build custom-customs.html: run ../day06.py on the puzzle's example (test2.txt), on test.txt (one group of four) and the real input; its last two lines are the one-line
set solutions (union, then intersection, summed over the groups) and the line before is solve()'s
pair, which must agree. The groups and both answers are injected; the page recounts each group as
the letters anyone answered and the letters everyone answered.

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
SCRIPT = os.path.join(DAY_DIR, "day06.py")


def solve(input_path):
    """Run day06.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "custom-customs.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import ast


def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    lines = printed["lines"]
    pair = ast.literal_eval(lines[-3])
    p1, p2 = int(lines[-2]), int(lines[-1])
    assert pair == (p1, p2), (pair, p1, p2)
    groups = [g.split() for g in open(os.path.join(DAY_DIR, name)).read().strip().split("\n\n")]
    return {"groups": groups, "answers": [p1, p2]}


ex = dataset("test2.txt")  # the puzzle's example
assert ex["answers"] == [11, 6], ex["answers"]
ex2 = dataset("test.txt")  # one group of four people who all answered a
assert ex2["answers"] == [1, 1], ex2["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [7283, 3520], inp["answers"]
print("example", ex["answers"], "input", inp["answers"], len(inp["groups"]), "groups")
write({"example": ex, "example2": ex2, "input": inp})
