"""Build step-counter.html for 2023 Day 21.

day21.py does part 1. day21b.py fits a quadratic with numpy's floating-point
solver and doesn't come out exactly, so this solves the day afresh and checks
the answers recorded in day21.txt (and the example's 16 plots in 6 steps):

1. Breadth-first search from S gives every plot's fewest steps d. A plot can
   be stood on after exactly n steps when d <= n and d has the same parity
   as n (step away and back to burn two steps).
2. Part 1: count the plots with d <= 64 and d even.
3. Part 2: the map repeats for ever. The input is 131 wide with S in the
   middle and clear lines through S and round the edge, so the reachable
   area grows like a diamond, one map further every 131 steps. 26501365 =
   65 + 202300 * 131, and the count at 65 + k*131 steps is a quadratic in
   k. Measure k = 0, 1, 2 with a BFS over a 5 x 5 tiling, then extend the
   quadratic with exact integer differences.

The page redoes the BFS itself (and checks its counts), then shows the tiled garden shaded by distance, the plots reachable at
any step count up to 327, and the three counts the quadratic is built from.
"""
import json
import os
import re
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def bfs(rows, reps):
    """Distances on a reps x reps tiling of the map, S in the middle tile."""
    n = len(rows)
    size = n * reps
    sr, sc = next((r, row.index("S")) for r, row in enumerate(rows) if "S" in row)
    off = n * (reps // 2)
    dist = [[-1] * size for _ in range(size)]
    dist[sr + off][sc + off] = 0
    q = deque([(sr + off, sc + off)])
    while q:  # step 1
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < size and 0 <= nc < size and dist[nr][nc] < 0 and rows[nr % n][nc % n] != "#":
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist


def count(dist, steps):
    return sum(1 for row in dist for d in row if 0 <= d <= steps and d % 2 == steps % 2)


def dataset(path, part1_steps, big):
    rows = [l.strip() for l in open(path) if l.strip()]
    n = len(rows)
    dist = bfs(rows, 5)
    p1 = count([row[2 * n:3 * n] for row in dist[2 * n:3 * n]], part1_steps)  # step 2: the middle tile only
    out = {"rows": rows, "reps": 5, "p1steps": part1_steps, "answers": [p1, None]}
    if big:  # step 3
        half = n // 2
        ys = [count(dist, half + k * n) for k in range(3)]
        k = (26501365 - half) // n
        assert half + k * n == 26501365
        d1, d2 = ys[1] - ys[0], ys[2] - 2 * ys[1] + ys[0]
        out["answers"][1] = ys[0] + d1 * k + d2 * k * (k - 1) // 2
        out["fit"] = ys
    return out


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day21.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"), 6, False)
assert ex["answers"][0] == 16, ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"), 64, True)
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], "fit", inp["fit"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
data["input"]["answers"] = [str(v) for v in inp["answers"]]
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "step-counter.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
