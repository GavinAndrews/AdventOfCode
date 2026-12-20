"""Build vents.html for 2021 Day 5.

day05.py reads test.txt whatever input it is given, so this solves the day
afresh and checks the answers recorded in day05.txt and the example's 5
and 12:

1. Each line of vents runs from x1,y1 to x2,y2: horizontal, vertical or at
   exactly 45 degrees. Step along it one point at a time.
2. Part 1 uses only the horizontal and vertical lines; part 2 adds the
   diagonals. Count the points where two or more lines cross.
"""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
DAY, OUT, EXAMPLE = "05", "vents.html", [5, 12]


def points(x1, y1, x2, y2):  # step 1
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    for i in range(max(abs(x2 - x1), abs(y2 - y1)) + 1):
        yield x1 + i * dx, y1 + i * dy


def dataset(path):
    lines = [list(map(int, re.findall(r"\d+", l))) for l in open(path) if l.strip()]
    answers = []
    for part in (1, 2):  # step 2
        seen = Counter(p for v in lines if part == 2 or v[0] == v[2] or v[1] == v[3] for p in points(*v))
        answers.append(sum(1 for n in seen.values() if n > 1))
    return {"lines": lines, "answers": answers}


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
