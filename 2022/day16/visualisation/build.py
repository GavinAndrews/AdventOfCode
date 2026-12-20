"""Build valves.html: load ../day16.py and call its read, part1 and part2 on the example and on the
real input. part1 and part2 return the best pressure with the plans that achieve it, as
(valve, minute opened) for you and, in part 2, for the elephant. The valves, tunnels, a force layout
of the tunnels, the plans and both answers are injected. The page replays the plans minute by minute
and checks the pressure released.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "valves.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import numpy as np


def layout(n, edges, steps=400, seed=16):
    """Fruchterman-Reingold: linked nodes pull together, all nodes push apart (as in 2023 Day 25)."""
    rng = np.random.default_rng(seed)
    pos = rng.random((n, 2))
    A = np.zeros((n, n))
    for a, b in edges:
        A[a, b] = A[b, a] = 1
    k = 1 / np.sqrt(n)
    t = 0.1
    for _ in range(steps):
        delta = pos[:, None, :] - pos[None, :, :]
        dist = np.maximum(np.linalg.norm(delta, axis=2), 0.01)
        force = (k * k / dist**2 - A * dist / k)[:, :, None] * delta
        move = force.sum(axis=1)
        length = np.maximum(np.linalg.norm(move, axis=1), 0.01)
        pos += move / length[:, None] * np.minimum(length, t)[:, None]
        t -= 0.1 / steps
    return (pos - pos.min(axis=0)) / (pos.max(axis=0) - pos.min(axis=0))


def dataset(name, path):
    ns = runpy.run_path(SCRIPT)
    flow, tunnels = ns["read"](path)
    (a1, p1), (a2, p2) = ns["part1"](flow, tunnels), ns["part2"](flow, tunnels)
    got = [a1, a2]
    if name == "example":
        assert got == [1651, 1707], got
    p1 = [[list(step) for step in plan] for plan in p1]
    p2 = [[list(step) for step in plan] for plan in p2]
    names = sorted(flow)
    idx = {n: i for i, n in enumerate(names)}
    edges = sorted({tuple(sorted((idx[a], idx[b]))) for a in names for b in tunnels[a]})
    for pl, T, ans in ((p1, 30, got[0]), (p2, 26, got[1])):
        assert sum(flow[v] * (T - m) for actor in pl for v, m in actor) == ans
    print(name, got, [len(a) for a in p1], [len(a) for a in p2])
    return {"name": name, "names": names, "flow": [flow[n] for n in names], "edges": [list(e) for e in edges],
            "pos": [[round(float(x), 4), round(float(y), 4)] for x, y in layout(len(names), edges)],
            "plans": [p1, p2], "answers": got}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
