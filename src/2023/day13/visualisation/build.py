"""Build mirrors.html for 2023 Day 13.

day13.py prints a lot of tracing and then a total that matches neither
recorded answer (day12b.py in this folder is a copy of another day), so this
solves the day afresh and checks the answers recorded in day13.txt and the
example's 405 and 400:

1. A mirror between rows i-1 and i reflects row i-1-k onto row i+k for as far
   as both exist. Count the cells that differ across it.
2. Part 1: the line with no differences. Part 2: exactly one cell (the
   smudge) is wrong, so the line with exactly one difference.
3. Columns are rows of the transposed pattern. Score columns to the left of
   a vertical line, or 100 x rows above a horizontal one.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def lines_with(rows, diffs):
    out = []
    for i in range(1, len(rows)):
        n = sum(a != b for k in range(min(i, len(rows) - i)) for a, b in zip(rows[i - 1 - k], rows[i + k]))  # step 1
        if n == diffs:
            out.append(i)
    return out


def mirror(pattern, diffs):  # steps 2 and 3
    rows = lines_with(pattern, diffs)
    if rows:
        return "row", rows[0], 100 * rows[0]
    cols = lines_with(["".join(c) for c in zip(*pattern)], diffs)
    return "col", cols[0], cols[0]


def dataset(path):
    pats = [b.split("\n") for b in open(path).read().strip().split("\n\n")]
    found = [[mirror(p, d) for d in (0, 1)] for p in pats]
    return {"patterns": pats, "found": found, "answers": [sum(f[d][2] for f in found) for d in (0, 1)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day13.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [405, 400], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], len(inp["patterns"]), "patterns")

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "mirrors.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
