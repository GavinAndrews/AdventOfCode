"""Build long-walk.html for 2023 Day 23.

This repeats day23.py's method so it can record each step for the page, and
checks the answers recorded in day23.txt and the example's 94 and 154:

1. The trails are corridors one square wide that meet only at a few
   junctions. Shrink the map to a graph: the junctions (plus start and end)
   are nodes, and each corridor between two is one edge whose weight is its
   length. Walking a corridor, a slope can only be gone down (part 1); in
   part 2 slopes are ordinary path.
2. The longest walk that never revisits a square is then the longest simple
   path in that small graph: depth-first search over every route, keeping
   the visited junctions as a bitmask.
3. One trick halves part 2's work: the end has a single neighbour, so once
   there the walk must go straight to the end.

The page draws the map, the junction graph and the best route for each part.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SLOPE = {">": (0, 1), "<": (0, -1), "v": (1, 0), "^": (-1, 0)}


def dataset(path):
    rows = [l.rstrip("\n") for l in open(path) if l.strip()]
    H, W = len(rows), len(rows[0])
    start, end = (0, rows[0].index(".")), (H - 1, rows[-1].index("."))
    open_ = lambda r, c: 0 <= r < H and 0 <= c < W and rows[r][c] != "#"
    nbrs = lambda r, c: [(r + dr, c + dc) for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)) if open_(r + dr, c + dc)]
    nodes = [start, end] + [(r, c) for r in range(H) for c in range(W) if rows[r][c] != "#" and len(nbrs(r, c)) > 2]
    index = {p: i for i, p in enumerate(nodes)}
    edges = {}  # (a, b, downhill_ok) -> (length, path squares)
    for a in nodes:  # step 1
        for first in nbrs(*a):
            path, prev, cur, ok = [a, first], a, first, True
            while cur not in index:
                ch = rows[cur[0]][cur[1]]
                nxt = [q for q in nbrs(*cur) if q != prev]
                if not nxt:
                    break
                prev, cur = cur, nxt[0]
                path.append(cur)
            else:
                for p, q in zip(path, path[1:]):
                    ch = rows[q[0]][q[1]]
                    if ch in SLOPE and (q[0] - p[0], q[1] - p[1]) != SLOPE[ch]:
                        ok = False
                    ch = rows[p[0]][p[1]]
                    if ch in SLOPE and (q[0] - p[0], q[1] - p[1]) != SLOPE[ch]:
                        ok = False
                key = (index[a], index[cur])
                if key not in edges or len(path) - 1 > edges[key][0]:
                    edges[key] = (len(path) - 1, path, ok)

    def longest(slippery):  # step 2
        adj = [[] for _ in nodes]
        for (a, b), (n, _, ok) in edges.items():
            if ok or not slippery:
                adj[a].append((b, n))
        # step 3: the junction next to the end leads only to the end
        last = [a for a in range(len(nodes)) if any(b == 1 for b, _ in adj[a])]
        best, best_route = -1, None
        stack = [(0, 1 << 0, 0, [0])]
        while stack:
            v, seen, dist, route = stack.pop()
            if v == 1:
                if dist > best:
                    best, best_route = dist, route
                continue
            if len(last) == 1 and v == last[0]:
                n = next(n for b, n in adj[v] if b == 1)
                stack.append((1, seen | 2, dist + n, route + [1]))
                continue
            for b, n in adj[v]:
                if not seen >> b & 1:
                    stack.append((b, seen | 1 << b, dist + n, route + [b]))
        return best, best_route

    out = {"rows": rows, "nodes": [list(p) for p in nodes],
           "edges": [[a, b, n, ok, [r * W + c for r, c in path]] for (a, b), (n, path, ok) in edges.items()],
           "answers": [], "routes": []}
    for slippery in (True, False):
        best, route = longest(slippery)
        out["answers"].append(best)
        out["routes"].append(route)
    return out


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day23.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [94, 154], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], len(inp["nodes"]), "junctions")

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "long-walk.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
