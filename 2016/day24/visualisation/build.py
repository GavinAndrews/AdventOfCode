"""Build air-duct-spelunking.html: the duct map, the shortest path between every pair of numbered locations, and the best order to
visit them.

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
SCRIPT = os.path.join(DAY_DIR, "day24.py")


def solve(input_path):
    """Run day24.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "air-duct-spelunking.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day24.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: a breadth-first search from each numbered location gives the distances between every pair,
# then every order of visiting locations 1..n is tried from 0 (part 2 returns to 0 at the end). The
# answers are checked against Day24Test.kt's expected values. The BFS also keeps parents, so the page
# can draw the actual paths.
from collections import deque
from itertools import permutations


def bfs(grid, start):
    dist, par, q = {start: 0}, {start: None}, deque([start])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                par[(nr, nc)] = (r, c)
                q.append((nr, nc))
    return dist, par


def dataset(name):
    grid = [l for l in open(os.path.join(DAY_DIR, name)).read().splitlines() if l]
    spots = {int(ch): (r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch.isdigit()}
    n = max(spots) + 1
    D, paths = [[0] * n for _ in range(n)], {}
    for i in range(n):
        dist, par = bfs(grid, spots[i])
        for j in range(n):
            D[i][j] = dist[spots[j]]
            p, node = [], spots[j]
            while node:
                p.append(node)
                node = par[node]
            paths[f"{i}-{j}"] = [list(x) for x in p[::-1]]
    best = {}
    for back in (False, True):
        tours = []
        for order in permutations(range(1, n)):
            route = (0,) + order + ((0,) if back else ())
            tours.append((sum(D[a][b] for a, b in zip(route, route[1:])), route))
        tours.sort()
        best["p2" if back else "p1"] = {"route": list(tours[0][1]), "len": tours[0][0], "count": len(tours),
                                         "hist": [t[0] for t in tours]}
    legs = {f"{a}-{b}": paths[f"{a}-{b}"] for p in best.values() for a, b in zip(p["route"], p["route"][1:])}
    return {"grid": grid, "spots": [list(spots[i]) for i in range(n)], "dist": D, "legs": legs,
            "p1": best["p1"], "p2": best["p2"], "answers": [best["p1"]["len"], best["p2"]["len"]]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 14 and data["input"]["answers"] == [462, 676]
write(data)
