"""Build snowverload.html for 2023 Day 25.

This repeats day25.py's method so it can record each step for the page, and
checks the answer recorded in day25.txt, and the example's 54:

1. The components and wires make an undirected graph. Exactly three wires
   join two halves, so they are a minimum edge cut of size 3; networkx's
   Stoer-Wagner finds a minimum cut and the two halves directly.
2. The answer is the product of the two halves' sizes.

For the page, the graph is laid out with a small Fruchterman-Reingold force
layout written with numpy (networkx's spring_layout needs scipy, which isn't
installed): linked nodes pull together, every pair pushes apart. The two
halves fall apart on their own, held by the three wires.
"""
import json
import os
import re

import networkx as nx
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def layout(n, edges, steps=300, seed=25):
    """Fruchterman-Reingold: linked nodes pull together, all nodes push apart."""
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
    return pos


def dataset(path):
    g = nx.Graph()
    for line in open(path):
        if line.strip():
            a, rest = line.split(":")
            for b in rest.split():
                g.add_edge(a.strip(), b)
    cut, (left, right) = nx.stoer_wagner(g)  # step 1
    assert cut == 3
    names = sorted(g)
    index = {n: i for i, n in enumerate(names)}
    edges = [(index[a], index[b]) for a, b in g.edges]
    cut_edges = sorted([index[a], index[b]] for a, b in g.edges if (a in left) != (b in left))
    pos = layout(len(names), edges)
    pos = (pos - pos.min(axis=0)) / (pos.max(axis=0) - pos.min(axis=0))
    side = set(left)
    return {"names": names, "pos": [[round(float(x), 4), round(float(y), 4)] for x, y in pos], "edges": [list(e) for e in edges],
            "side": [int(n in side) for n in names], "cut": cut_edges, "sizes": [len(left), len(right)],
            "answer": len(left) * len(right)}  # step 2


recorded = int(re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day25.txt"), encoding="utf-8").read())[0])
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answer"] == 54, ex["answer"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answer"] == recorded, (inp["answer"], recorded)
print("example", ex["sizes"], "input", inp["sizes"], inp["answer"], "cut", [[inp["names"][a], inp["names"][b]] for a, b in inp["cut"]])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "snowverload.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
