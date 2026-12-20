"""Build cosmic-expansion.html for 2023 Day 11.

day11.py has `part = 1` fixed at the top, so it prints only part 1; this
solves both parts afresh and checks the answers recorded in day11.txt and the
example's 374, 1030 (factor 10) and 8410 (factor 100):

1. Every empty row and empty column grows to `factor` copies of itself.
   A galaxy's new coordinate is its old one plus (factor - 1) for each empty
   line before it.
2. Distances are Manhattan distances, so the sum over all pairs splits into
   a sum over x and a sum over y. Sorted, the k-th coordinate is the larger
   one in k pairs, so it adds k * x_k minus the sum of those before it.
3. The total is linear in the factor: S(f) = S(1) + (f - 1) * E, where E
   counts, over all pairs, the empty lines between them.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def pair_sum(values):  # step 2
    total, before = 0, 0
    for k, v in enumerate(sorted(values)):
        total += k * v - before
        before += v
    return total


def total(rows, factor):  # step 1
    gal = [(x, y) for y, row in enumerate(rows) for x, ch in enumerate(row) if ch == "#"]
    ex = [x for x in range(len(rows[0])) if all(r[x] == "." for r in rows)]
    ey = [y for y, r in enumerate(rows) if "#" not in r]
    move = lambda v, empty: v + (factor - 1) * sum(e < v for e in empty)
    return pair_sum([move(x, ex) for x, _ in gal]) + pair_sum([move(y, ey) for _, y in gal])


def dataset(path):
    rows = [l.strip() for l in open(path) if l.strip()]
    a, b = total(rows, 1), total(rows, 2)
    assert total(rows, 10 ** 6) == a + (10 ** 6 - 1) * (b - a)  # step 3
    return {"rows": rows, "answers": [b, total(rows, 10 ** 6)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day11.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
ex_rows = ex["rows"]
assert ex["answers"][0] == 374 and total(ex_rows, 10) == 1030 and total(ex_rows, 100) == 8410
ex["answers"][1] = total(ex_rows, 10 ** 6)
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "cosmic-expansion.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
