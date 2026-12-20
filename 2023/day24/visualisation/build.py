"""Build hailstones.html for 2023 Day 24.

Loads ../day24.py and uses its read, crossing (part 1, in x and y, exact)
and rock (part 2: the six linear equations left after subtracting the
cross-product conditions of stones 0 and 1, and 0 and 2) on the example and
the real input. Checked against day24.txt and the example's 2 and 47. For the
page it also records which pairs cross inside the area, and the time the rock
hits each stone, t_i = (p_i.x - P.x) / (V.x - v_i.x).
"""
import json
import os
import re
import runpy
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


NS = runpy.run_path(os.path.join(DAY_DIR, "day24.py"))
read, crossing = NS["read"], NS["crossing"]


def dataset(path, lo, hi):
    stones = read(path)
    inside = []
    for i, j in combinations(range(len(stones)), 2):
        c = crossing(stones[i], stones[j])
        if c and c[0] >= 0 and c[1] >= 0 and lo <= c[2] <= hi and lo <= c[3] <= hi:
            inside.append([i, j, round(float((c[2] - lo) / (hi - lo)), 5), round(float((c[3] - lo) / (hi - lo)), 5)])  # place in the area, 0-1
    rock = NS["rock"](stones)
    assert len(inside) == NS["part1"](stones, lo, hi)
    times = []
    for s in stones:
        k = next(k for k in range(3) if rock[3 + k] != s[3 + k])
        t = Fraction(s[k] - rock[k], rock[3 + k] - s[3 + k])
        assert t.denominator == 1 and t >= 0 and all(rock[q] + t * rock[3 + q] == s[q] + t * s[3 + q] for q in range(3))
        times.append(int(t))
    return {"stones": [list(s) for s in stones], "area": [lo, hi], "crossings": inside, "rock": rock, "times": times,
            "answers": [len(inside), sum(rock[:3])]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day24.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"), 7, 27)
assert ex["answers"] == [2, 47], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"), 200000000000000, 400000000000000)
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], "rock", inp["rock"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
data["input"]["stones"] = [[str(v) for v in s] for s in inp["stones"]]  # positions are past 2^53
data["example"]["stones"] = [[str(v) for v in s] for s in ex["stones"]]
data["input"]["rock"] = [str(v) for v in inp["rock"]]
data["example"]["rock"] = [str(v) for v in ex["rock"]]
data["input"]["answers"] = [str(v) for v in inp["answers"]]
data["example"]["answers"] = [str(v) for v in ex["answers"]]
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "hailstones.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
