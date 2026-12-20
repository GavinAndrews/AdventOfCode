"""Build reindeer-maze.html: run ../day16.py on the examples and on the real input and inject the maze, the cheapest cost from
the start to each tile (best facing), the tiles on any best path, and one best path, all from
day16.py's two Dijkstra runs. Both answers are checked against day16.py and the first example
against the puzzle.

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
SCRIPT = os.path.join(DAY_DIR, "day16.py")


def solve(input_path):
    """Run day16.py on input_path (it reads input.txt from the current directory).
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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part"))
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "reindeer-maze.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import networkx as nx


def dataset(name, path):
    ns, printed = solve(path)
    grid, maze, fs, tf, best = ns["grid"], ns["maze"], ns["from_start"], ns["to_finish"], ns["best"]
    rows = [l.rstrip("\n") for l in open(path) if l.strip()]
    cost = {}
    for state, d in fs.items():
        if state != "finish":
            cost[state[0]] = min(cost.get(state[0], d), d)
    on = {s[0] for s in maze if s != "finish" and fs.get(s, 1e18) + tf.get(s, 1e18) == best}
    route = [s[0] for s in nx.dijkstra_path(maze, (ns["start"], 0), "finish")[:-1]]
    assert str(best) == printed["Part 1"] and str(len(on)) == printed["Part 2"]
    if name == "example":
        assert (best, len(on)) == (7036, 45)
    print(name, best, len(on))
    W = len(rows[0])
    return {"name": name, "rows": rows, "cost": [cost.get((r, c), -1) for r in range(len(rows)) for c in range(W)],
            "best": sorted(r * W + c for r, c in on), "route": [r * W + c for r, c in route], "answers": [best, len(on)]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
