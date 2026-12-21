"""Build sand-slabs.html for 2023 Day 22.

This repeats day22.py's method so it can record each step for the page, and
checks the answers recorded in day22.txt and the example's 5 and 7:

1. Let the bricks fall, lowest first: keep the height of the top of the pile
   over every (x, y) column; a brick comes to rest one above the highest top
   under its footprint. The bricks it rests on are the ones whose top is at
   that height there: its supports.
2. Part 1: a brick can be removed safely if every brick resting on it has
   another support.
3. Part 2: remove one brick, then a brick falls when all of its supports
   have fallen. Go up in order of height, so each brick is decided after
   everything below it. Sum the count over every brick.

The page shows the settled pile from the front and the side, coloured by how
many bricks would fall.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def dataset(path):
    bricks = [list(map(int, re.findall(r"\d+", l))) for l in open(path) if l.strip()]
    bricks.sort(key=lambda b: min(b[2], b[5]))
    top, owner = {}, {}  # (x, y) -> height of the top, and which brick it is
    settled, below = [], []
    for i, (x1, y1, z1, x2, y2, z2) in enumerate(bricks):  # step 1
        cols = [(x, y) for x in range(min(x1, x2), max(x1, x2) + 1) for y in range(min(y1, y2), max(y1, y2) + 1)]
        rest = max((top.get(c, 0) for c in cols), default=0)
        h = abs(z2 - z1)
        z = rest + 1
        sup = sorted({owner[c] for c in cols if top.get(c, 0) == rest and c in owner})
        for c in cols:
            top[c], owner[c] = z + h, i
        settled.append([min(x1, x2), min(y1, y2), z, max(x1, x2), max(y1, y2), z + h])
        below.append(sup)
    above = [[] for _ in bricks]
    for i, sup in enumerate(below):
        for s in sup:
            above[s].append(i)
    safe = [all(len(below[j]) > 1 for j in above[i]) for i in range(len(bricks))]  # step 2
    order = sorted(range(len(bricks)), key=lambda i: settled[i][2])
    falls = []
    for i in range(len(bricks)):  # step 3
        gone = {i}
        for j in order:
            if j != i and settled[j][2] > settled[i][2] and below[j] and all(s in gone for s in below[j]):
                gone.add(j)
        falls.append(len(gone) - 1)
    return {"bricks": settled, "below": below, "safe": safe, "falls": falls, "answers": [sum(safe), sum(falls)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day22.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [5, 7], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], "pile height", max(b[5] for b in inp["bricks"]))

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "sand-slabs.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
