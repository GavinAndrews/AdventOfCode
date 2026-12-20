"""Build tilting-platform.html for 2023 Day 14.

day14.py is empty; day14b.py solves both parts, printing bare numbers. This
runs day14b.py on the example and on the input (copied to input.txt in a
temporary folder), checks its two numbers against the answers recorded in
day14.txt (and the example's 136 and 64), and keeps what it found:

1. Tilting moves every round rock as far as it will roll; between square
   rocks, a column just sorts its round rocks to the far end.
2. A spin cycle tilts north, west, south, east. The platform soon repeats:
   after `transient` cycles it loops with period `period`, so cycle
   1,000,000,000 is the same as cycle transient + (10^9 - transient) mod
   period.

The page redoes the tilts itself and checks the loop and both loads.
"""
import contextlib
import io
import json
import os
import re
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def solve(input_path):
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(input_path, os.path.join(tmp, "input.txt"))
        cwd = os.getcwd()
        os.chdir(tmp)
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                ns = runpy.run_path(os.path.join(DAY_DIR, "day14b.py"))
        finally:
            os.chdir(cwd)
    return ns, [int(x) for x in out.getvalue().split()]


def dataset(path):
    ns, got = solve(path)
    rows = [l.strip() for l in open(path) if l.strip()]
    return {"rows": rows, "answers": got, "transient": ns["transient"], "period": ns["period"]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day14.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [136, 64], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], ex["transient"], ex["period"], "input", inp["answers"], inp["transient"], inp["period"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "tilting-platform.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
