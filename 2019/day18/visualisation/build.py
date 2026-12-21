"""Build many-worlds.html: the order the robots collect the keys in, walked tile by tile, for one robot and then four.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day18.py")


def solve(input_path):
    """Run day18.py on input_path (it reads input.txt from the current directory).
    Returns its global names and its printed answers."""
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(input_path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ns = runpy.run_path(SCRIPT)
        finally:
            os.chdir(old)
    lines = out.getvalue().splitlines()
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "many-worlds.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day18.py's fewest_steps() returns only the cost, so this runs the same Dijkstra over its
# key_routes() and keeps each state's parent, to recover the order the keys are taken in;
# then a breadth-first search fills in the tiles walked between each key and the next.
import heapq
from collections import deque

fns = runpy.run_path(SCRIPT)


def order(grid):
    routes = fns["key_routes"](grid)
    robots = tuple(sorted(p for p in routes if p[0] == "@"))
    every = sum(1 << (ord(p) - 97) for p in routes if not p.startswith("@"))
    queue, best, parent = [(0, robots, 0)], {(robots, 0): 0}, {}
    while queue:
        cost, at, held = heapq.heappop(queue)
        if held == every:
            break
        if best[(at, held)] < cost:
            continue
        for i, here in enumerate(at):
            for key, (dist, doors) in routes[here].items():
                bit = 1 << (ord(key) - 97)
                if held & bit or doors & ~held:
                    continue
                state = (at[:i] + (key,) + at[i + 1:], held | bit)
                if cost + dist < best.get(state, 1 << 60):
                    best[state] = cost + dist
                    parent[state] = ((at, held), i, key, dist)
                    heapq.heappush(queue, (cost + dist, state[0], state[1]))
    moves, state = [], (at, held)
    while state in parent:
        state, i, key, dist = parent[state][0], *parent[state][1:]
        moves.append([i, key, dist])
    return cost, moves[::-1]


def tiles(grid, a, b):
    prev, todo = {a: None}, deque([a])
    while todo:
        p = todo.popleft()
        if p == b:
            break
        x, y = p
        for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if n not in prev and grid[n[1]][n[0]] != "#":
                prev[n] = p
                todo.append(n)
    out = []
    while b is not None:
        out.append(list(b))
        b = prev[b]
    return out[::-1]


def run(grid):
    cost, moves = order(grid)
    where = {}
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c != "#" and c != ".":
                where.setdefault(c, []).append((x, y))
    pos = sorted(where["@"], key=lambda p: (p[1], p[0]))
    pos = [p for p in pos]
    starts = list(pos)
    for m in moves:
        i, key = m[0], m[1]
        target = where[key][0]
        m.append(tiles(grid, pos[i], target))
        assert len(m[3]) - 1 == m[2]
        pos[i] = target
    return {"steps": cost, "moves": moves, "starts": [list(p) for p in starts]}


def dataset(name, expect):
    grid = fns["read_grid"](os.path.join(DAY_DIR, name))
    d = {"grid": grid, "p1": run(grid)}
    # part 2 splits a vault with one robot; the puzzle's part 2 examples come already split
    # (and some part 1 examples have no room round the robot to split)
    robots = sum(r.count("@") for r in grid)
    y = next((y for y, r in enumerate(grid) if "@" in r), 0)
    x = grid[y].find("@")
    if robots == 1 and all(grid[y + dy][x + dx] == "." for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx):
        d["grid2"] = fns["split_vault"](grid)
        d["p2"] = run(d["grid2"])
    got = [d["p1"]["steps"], d["p2"]["steps"] if "p2" in d else None]
    assert got[:len(expect)] == expect, (name, got)
    return d


data = {
    "example": dataset("test4.txt", [136]),
    "example2": dataset("test5.txt", [81]),
    "example3": dataset("test9.txt", [72]),
    "input": dataset("input.txt", [7048, 1836]),
}
print({k: [v["p1"]["steps"], v.get("p2", {}).get("steps")] for k, v in data.items()})
write(data)
