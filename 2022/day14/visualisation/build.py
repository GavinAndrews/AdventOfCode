"""Build regolith.html for 2022 Day 14.

The page replays the grains one by one, so this pours them the same way
../day14.py does part 1, recording the order they come to rest in, and checks
the counts against day14.py's part1 and part2 (whose part 2 counts the
reachable squares row by row instead), the answers recorded in day14.txt and
the example's 24 and 93:

1. Draw the rock paths. A grain falls from (500, 0): straight down if it can,
   else down-left, else down-right; when none is free it comes to rest.
2. Part 1 stops when a grain falls past the lowest rock into the abyss.
3. Part 2 adds an endless floor two below the lowest rock and stops when a
   grain comes to rest at the source itself.
4. Each grain follows the path of the one before it as far as the spot that
   grain filled, so keep that path as a stack and start each new grain from
   the top of it, not from the source.
"""
import json
import os
import re
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def parse(path):
    rock = set()
    for line in open(path):
        pts = [tuple(map(int, p.split(","))) for p in line.strip().split(" -> ") if p]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):  # step 1
            for x in range(min(x1, x2), max(x1, x2) + 1):
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    rock.add((x, y))
    return rock


def pour(rock, floor):
    low = max(y for _, y in rock)
    full, order, path = set(rock), [], [(500, 0)]
    while path:
        x, y = path[-1]  # step 4
        if not floor and y > low:  # step 2
            break
        for nx in (x, x - 1, x + 1):
            if (nx, y + 1) not in full and not (floor and y + 1 == low + 2):
                path.append((nx, y + 1))
                break
        else:
            full.add((x, y))
            order.append([x, y])
            path.pop()
    return order


def dataset(path):
    rock = parse(path)
    o1, o2 = pour(rock, False), pour(rock, True)  # step 3: part 2 ends when (500, 0) fills
    ns = runpy.run_path(os.path.join(DAY_DIR, "day14.py"))
    assert [len(o1), len(o2)] == [ns["part1"](ns["read"](path)), ns["part2"](ns["read"](path))]
    return {"rock": sorted(list(r) for r in rock), "orders": [o1, o2], "answers": [len(o1), len(o2)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day14.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [24, 93], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "regolith.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
