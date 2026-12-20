"""Build guard-patrol.html for 2024 Day 6.

day06.py tries an obstacle on every square of the map and prints bare
numbers, so this solves the day afresh (checked against the answers recorded
in day06.txt and the example's 41 and 6):

1. Walk the guard: step forward, or turn right if a wall is ahead, until she
   leaves the map. The squares visited are part 1.
2. A new obstacle can only matter on a square she visits, so try just those
   (never her start). Put it there and walk again; it is a loop if she is ever
   at the same square facing the same way twice.

The page draws the patrol, every loop-making obstacle, and the loop each one
causes.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def walk(rows, start, extra=None):
    """The squares in visiting order, and whether she loops."""
    H, W = len(rows), len(rows[0])
    (r, c), d = start, 0
    seen, order = {(r, c, 0)}, [(r, c)]
    while True:
        nr, nc = r + DIRS[d][0], c + DIRS[d][1]
        if not (0 <= nr < H and 0 <= nc < W):
            return order, False
        if rows[nr][nc] == "#" or (nr, nc) == extra:
            d = (d + 1) % 4
        else:
            r, c = nr, nc
            order.append((r, c))
        if (r, c, d) in seen:
            return order, True
        seen.add((r, c, d))


def dataset(path):
    rows = [l.strip() for l in open(path) if l.strip()]
    W = len(rows[0])
    start = next((r, row.index("^")) for r, row in enumerate(rows) if "^" in row)
    order, _ = walk(rows, start)
    visited = list(dict.fromkeys(order))
    loops = [p for p in visited[1:] if walk(rows, start, p)[1]]
    return {"rows": rows, "path": [r * W + c for r, c in order], "loops": [r * W + c for r, c in loops],
            "answers": [len(visited), len(loops)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day06.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [41, 6], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "guard-patrol.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
