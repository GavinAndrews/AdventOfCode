"""Build robots.html: run ../day10.py, recover an actual move sequence for both parts in every
region, and inject them into template.html.

day10.py only returns the lengths, so this replays the same searches with parent pointers and
checks the lengths agree.

Run from anywhere:  python build.py
"""
import contextlib
import heapq
import io
import json
import os
import runpy
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)

os.chdir(DAY_DIR)  # day10.py reads input.txt from the current directory
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path("day10.py")
regions, prepare, part1, part2 = ns["regions"], ns["prepare"], ns["part1"], ns["part2"]
LETTERS = "UDLR"  # the order of day10.MOVES


def shortest_route(nxt, dist, robot):
    """One shortest route from robot to its shelter, as letters: always step downhill in dist."""
    route, t = [], robot
    while dist[t]:
        d = next(d for d in range(4) if dist[nxt[t][d]] == dist[t] - 1)
        route.append(LETTERS[d])
        t = nxt[t][d]
    return "".join(route)


def broadcast(nxt, dist, start):
    """part2's A*, remembering how each state was reached. Returns (moves, states expanded)."""
    def h(state):
        return max(dist[x] for x in state)

    best, parent = {start: 0}, {start: None}
    heap, expanded = [(h(start), 0, start)], 0
    while heap:
        f, g, state = heapq.heappop(heap)
        if g > best[state]:
            continue
        expanded += 1
        if f == g:
            moves = []
            while parent[state]:
                state, d = parent[state]
                moves.append(LETTERS[d])
            return "".join(reversed(moves)), expanded
        for d in range(4):
            new = tuple(nxt[x][d] for x in state)
            if g + 1 < best.get(new, float("inf")):
                best[new] = g + 1
                parent[new] = (state, d)
                heapq.heappush(heap, (g + 1 + h(new), g + 1, new))
    raise ValueError("no solution")


data = []
for n, grid in enumerate(regions):
    nxt, dist, robots = prepare(grid)
    routes = [shortest_route(nxt, dist, r) for r in robots]
    moves, expanded = broadcast(nxt, dist, robots)
    assert sum(map(len, routes)) == part1(grid), f"region {n}: part 1 routes disagree with day10.py"
    assert len(moves) == part2(grid), f"region {n}: part 2 moves disagree with day10.py"
    data.append({"grid": grid, "routes": routes, "moves": moves, "expanded": expanded})
    print(f"region {n}: {len(grid[0])} x {len(grid)}, {len(robots)} robots, "
          f"part 1 {sum(map(len, routes))} moves, part 2 {len(moves)} moves ({expanded:,} states expanded)")

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
with open(os.path.join(HERE, "robots.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", os.path.join(HERE, "robots.html"))
