"""Build treetop.html for 2022 Day 8.

day08.py ends by asserting its answers for the real input, so the build runs
it with those last two lines removed, in a scratch folder whose input.txt is
the example or the real input, and calls its part_1() and part_2() itself.
The page recomputes both from the grid (checked against these) and draws:

1. Part 1: a tree is visible if it is taller than every tree between it and
   some edge. day08.py sweeps in from each of the four sides, keeping the
   tallest tree so far.
2. Part 2: from each tree look in each direction until the first tree at
   least as tall (or the edge); the scenic score is the product of the four
   viewing distances.
"""
import contextlib
import io
import json
import os
import re
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
src = open(os.path.join(DAY_DIR, "day08.py"), encoding="utf-8").read()
src = "\n".join(l for l in src.splitlines() if not l.startswith("assert part_"))


def dataset(path):
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            ns = {"__name__": "day08"}
            with contextlib.redirect_stdout(io.StringIO()):
                exec(src, ns)
                answers = [int(ns["part_1"]()), int(ns["part_2"]())]
        finally:
            os.chdir(old)
    return {"rows": [l.strip() for l in open(path) if l.strip()], "answers": answers}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day08.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [21, 8], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "treetop.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
