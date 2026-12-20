"""Build boat-races.html for 2023 Day 6.

day06.py counts every press time by brute force and reads part 2 from a
hand-joined input2.txt, so this solves both parts afresh from input.txt and
checks the answers recorded in day06.txt and the example's 288 and 71503:

1. Holding the button for p of the race's t milliseconds sends the boat
   p * (t - p) millimetres. It beats the record d when p^2 - t p + d < 0,
   that is strictly between the roots (t -+ sqrt(t^2 - 4d)) / 2.
2. Count the whole numbers strictly between the roots (isqrt keeps it exact,
   and the two ends are nudged in where a root is a whole number).
3. Part 1 multiplies the counts; part 2 reads the digits of each line as one
   number, one long race.
"""
import json
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def ways(t, d):
    disc = t * t - 4 * d
    if disc <= 0:
        return 0, None, None
    r = math.isqrt(disc)
    lo = (t - r) // 2  # largest whole p at or below the low root (step 1)
    while lo * (t - lo) <= d:
        lo += 1
    hi = t - lo  # the parabola is symmetric about t / 2
    return hi - lo + 1, lo, hi  # step 2


def dataset(path):
    lines = [l for l in open(path) if l.strip()]
    times, dists = ([int(x) for x in l.split(":")[1].split()] for l in lines)
    races = [[t, d, *ways(t, d)] for t, d in zip(times, dists)]
    big = [int("".join(l.split(":")[1].split())) for l in lines]  # step 3
    long = [*big, *ways(*big)]
    for t, d, n, lo, hi in races + [long]:
        if t < 10 ** 6:
            assert n == sum(p * (t - p) > d for p in range(t + 1))
    return {"races": races, "long": long, "answers": [math.prod(r[2] for r in races), long[2]]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day06.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [288, 71503], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "boat-races.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
