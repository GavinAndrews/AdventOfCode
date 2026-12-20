"""Build hill-climbing.html for 2022 Day 12.

day12.py builds a networkx DiGraph and asks for shortest paths from S (and,
for part 2, from every 'a'). For the page it is handier to have the distance
from every square at once, so this does one breadth-first search *backwards*
from E and checks the answers recorded in day12.txt and the example's 31 and
29:

1. Heights run a..z, with S at a and E at z. A step may climb at most one,
   or drop any amount.
2. Search backwards from E: square p can be reached from q (one step before
   it) when height(p) - height(q) <= 1. A breadth-first search gives every
   square's distance to E.
3. Part 1 is the distance at S; part 2 is the least distance over all
   squares at height a. One search answers both.
"""
import json
import os
import re
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def dataset(path):
    rows = [l.strip() for l in open(path) if l.strip()]
    H, W = len(rows), len(rows[0])
    find = lambda ch: next((x, y) for y in range(H) for x in range(W) if rows[y][x] == ch)
    S, E = find("S"), find("E")
    h = [[ord({"S": "a", "E": "z"}.get(c, c)) - 97 for c in r] for r in rows]  # step 1
    dist = [[-1] * W for _ in range(H)]
    dist[E[1]][E[0]] = 0
    q = deque([E])
    while q:  # step 2
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < W and 0 <= ny < H and dist[ny][nx] < 0 and h[y][x] - h[ny][nx] <= 1:
                dist[ny][nx] = dist[y][x] + 1
                q.append((nx, ny))
    p1 = dist[S[1]][S[0]]  # step 3
    p2 = min(dist[y][x] for y in range(H) for x in range(W) if h[y][x] == 0 and dist[y][x] >= 0)
    return {"rows": rows, "S": S, "E": E, "dist": dist, "answers": [p1, p2]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day12.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [31, 29], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "hill-climbing.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
