"""Build crab-alignment.html for 2021 Day 7.

day07.py has `part = 2` fixed (and prints the last crab's position, not the
best one), so this solves both parts afresh and checks the answers recorded
in day07.txt and the example's 37 and 168:

1. Try every position from the smallest crab to the largest and add up
   every crab's fuel to get there, as day07.py does.
2. Part 1: a move of d costs d, so the best position is a median.
3. Part 2: a move of d costs 1 + 2 + ... + d = d(d + 1)/2. Treating the
   position as a real number, the best one is within half a step of the
   mean, so the best whole position is the whole number on one side of it
   or the other.
The page draws both totals for every position.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
DAY, OUT, EXAMPLE = "07", "crab-alignment.html", [37, 168]


def dataset(path):
    crabs = [int(x) for x in open(path).read().split(",")]
    lo, hi = min(crabs), max(crabs)
    c1 = [sum(abs(c - p) for c in crabs) for p in range(lo, hi + 1)]  # step 1
    c2 = [sum(abs(c - p) * (abs(c - p) + 1) // 2 for c in crabs) for p in range(lo, hi + 1)]
    b1, b2 = lo + c1.index(min(c1)), lo + c2.index(min(c2))
    s = sorted(crabs)
    assert sum(abs(c - s[len(s) // 2]) for c in crabs) == min(c1)  # step 2
    assert abs(b2 - sum(crabs) / len(crabs)) < 1.5  # step 3
    return {"crabs": crabs, "lo": lo, "cost": [c1, c2], "best": [b1, b2], "answers": [min(c1), min(c2)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, f"day{DAY}.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == EXAMPLE, ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert [int(a) for a in inp["answers"]] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, OUT)
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
