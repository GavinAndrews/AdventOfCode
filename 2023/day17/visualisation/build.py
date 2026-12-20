"""Build crucible.html for 2023 Day 17.

day17.py and day17b.py print bare numbers and take a while, and the page
needs the routes, so this solves the day afresh with a smaller search and
checks the answers recorded in day17.txt and the examples' 102 and 94:

1. Only turns matter: a state is a block and whether the crucible arrived
   moving across or up/down. From each state, turn and go straight for
   between lo and hi blocks (1-3 in part 1, 4-10 for the ultra crucible),
   paying the heat of every block entered.
2. Dijkstra's algorithm over those states gives the least heat loss to the
   bottom-right block. Keeping each state's predecessor recovers the route.

The page draws the city's heat, the least heat loss to each block, and the
best route for each part.
"""
import heapq
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def search(rows, lo, hi):
    H, W = len(rows), len(rows[0])
    heat = [[int(ch) for ch in row] for row in rows]
    dist, prev = {}, {}
    pq = [(0, 0, 0, 0, None), (0, 0, 0, 1, None)]  # cost, r, c, axis (0: arrived moving across, 1: up/down)
    best_cell = [[None] * W for _ in range(H)]
    while pq:  # step 2
        d, r, c, axis, p = heapq.heappop(pq)
        if (r, c, axis) in dist:
            continue
        dist[r, c, axis], prev[r, c, axis] = d, p
        if best_cell[r][c] is None:
            best_cell[r][c] = d
        if (r, c) == (H - 1, W - 1):
            end = (r, c, axis)
            break
        for dr, dc in (((1, 0), (-1, 0)) if axis == 0 else ((0, 1), (0, -1))):  # step 1: turn
            cost = d
            for k in range(1, hi + 1):
                nr, nc = r + dr * k, c + dc * k
                if not (0 <= nr < H and 0 <= nc < W):
                    break
                cost += heat[nr][nc]
                if k >= lo and (nr, nc, 1 - axis) not in dist:
                    heapq.heappush(pq, (cost, nr, nc, 1 - axis, (r, c, axis)))
    corners, s = [], end
    while s:
        corners.append([s[0], s[1]])
        s = prev[s]
    return dist[end], corners[::-1], [x if x is not None else -1 for row in best_cell for x in row]


def dataset(path):
    rows = [l.strip() for l in open(path) if l.strip()]
    a1, r1, b1 = search(rows, 1, 3)
    a2, r2, b2 = search(rows, 4, 10)
    return {"rows": rows, "answers": [a1, a2], "routes": [r1, r2], "best": [b1, b2]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day17.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [102, 94], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "crucible.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
