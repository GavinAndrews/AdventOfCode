"""Build digital-plumber.html: every program and pipe, laid out group by group, with program 0's group picked out.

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
SCRIPT = os.path.join(DAY_DIR, "day12.py")


def solve(input_path):
    """Run day12.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "digital-plumber.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day12.py's read_pipes(), part1() and part2(). Each group (connected component) is laid out
# on its own with networkx's spring layout, then the groups are packed in rows, largest first.
import math
import networkx as nx

fns = runpy.run_path(SCRIPT)


def dataset(name):
    g = fns["read_pipes"](os.path.join(DAY_DIR, name))
    comps = sorted(nx.connected_components(g), key=lambda c: (0 not in c, -len(c), min(c)))
    pos, x, y, rowh, W = {}, 0.0, 0.0, 0.0, None
    sizes = [math.sqrt(len(c)) for c in comps]
    W = max(sizes[0] * 1.6, math.sqrt(sum(s * s for s in sizes)) * 1.5)
    for c, s in zip(comps, sizes):
        sub = g.subgraph(c)
        lay = nx.spring_layout(sub, seed=1, iterations=80) if len(c) > 1 else {next(iter(c)): (0, 0)}
        if x + s > W:
            x, y, rowh = 0.0, y + rowh + 0.4, 0.0
        for n, (px, py) in lay.items():
            pos[n] = (x + s / 2 + px * s * 0.45, y + s / 2 + py * s * 0.45)
        x += s + 0.4
        rowh = max(rowh, s)
    nodes = sorted(g.nodes)
    index = {n: i for i, n in enumerate(nodes)}
    group = {n: k for k, c in enumerate(comps) for n in c}
    return {"xy": [[round(pos[n][0], 3), round(pos[n][1], 3)] for n in nodes], "ids": nodes, "group": [group[n] for n in nodes],
            "edges": [[index[a], index[b]] for a, b in g.edges if a != b], "sizes": [len(c) for c in comps],
            "answers": [fns["part1"](g), fns["part2"](g)]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [6, 2] and data["input"]["answers"] == [283, 195]
write(data)
