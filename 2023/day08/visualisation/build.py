"""Build haunted-wasteland.html for 2023 Day 8.

day08.py has `part = 2` fixed at the top, so it prints only part 2; this
solves both parts afresh and checks the answers recorded in day08.txt and
the examples' 2, 6 and 6:

1. Follow the left/right instructions, over and over, from AAA until ZZZ.
2. Part 2 runs a ghost from every node ending in A. Walking them all together
   would take far too long, but each ghost's walk is a loop: it first reaches
   a Z node after T steps, and then again after exactly 2T, 3T, ... (checked
   here; in the input each T is also a whole number of passes through the
   instructions). So they all stand on Z nodes together first at the lowest
   common multiple of the T's.

The page lays the network out with a force layout (linked nodes pull
together, all nodes push apart: the numpy layout from Day 25), which shows
it is made of separate rings, one per ghost; each ring is laid out on its own.
"""
import json
import math
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def layout(n, edges, steps=300, seed=8):
    """Fruchterman-Reingold: linked nodes pull together, all nodes push apart."""
    rng = np.random.default_rng(seed)
    pos = rng.random((n, 2))
    A = np.zeros((n, n))
    for a, b in edges:
        if a != b:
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


def parse(path):
    text = open(path).read().split("\n\n")
    net = {m[0]: (m[1], m[2]) for m in re.findall(r"(\w+) = \((\w+), (\w+)\)", text[1])}
    return text[0].strip(), net


def walk(moves, net, node, done, limit):
    hits, t = [], 0
    while len(hits) < limit:
        node = net[node][moves[t % len(moves)] == "R"]
        t += 1
        if done(node):
            hits.append(t)
    return hits


def part1(path):
    moves, net = parse(path)
    return walk(moves, net, "AAA", lambda n: n == "ZZZ", 1)[0]  # step 1


def dataset(path, with_part1):
    moves, net = parse(path)
    starts = sorted(n for n in net if n.endswith("A"))
    periods = []
    for s in starts:  # step 2
        h = walk(moves, net, s, lambda n: n.endswith("Z"), 3)
        assert h[1] == 2 * h[0] and h[2] == 3 * h[0], (s, h)
        periods.append(h[0])
    names = sorted(net)
    index = {n: i for i, n in enumerate(names)}
    edges = [(index[a], index[b]) for a in names for b in net[a]]
    comp = list(range(len(names)))  # the separate rings: lay each out alone, in a grid
    find = lambda a: a if comp[a] == a else find(comp[a])
    for a, b in edges:
        comp[find(a)] = find(b)
    groups = sorted({find(i) for i in range(len(names))}, key=lambda r: min(i for i in range(len(names)) if find(i) == r))
    cols = math.ceil(math.sqrt(len(groups) * 1.4))
    rows = math.ceil(len(groups) / cols)
    pos = np.zeros((len(names), 2))
    for g, root in enumerate(groups):
        members = [i for i in range(len(names)) if find(i) == root]
        local = {m: k for k, m in enumerate(members)}
        p = layout(len(members), [(local[a], local[b]) for a, b in edges if a in local])
        p = (p - p.min(axis=0)) / np.maximum(p.max(axis=0) - p.min(axis=0), 1e-9)
        pos[members] = (p * 0.84 + 0.08 + [g % cols, g // cols]) / [cols, rows]
    return {"moves": moves, "names": names, "next": [[index[l], index[r]] for l, r in (net[n] for n in names)],
            "pos": [[round(float(x), 4), round(float(y), 4)] for x, y in pos],
            "starts": [index[s] for s in starts], "periods": periods,
            "answers": [part1(path) if with_part1 else None, math.lcm(*periods)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day08.txt"), encoding="utf-8").read())]
assert part1(os.path.join(DAY_DIR, "test.txt")) == 2 and part1(os.path.join(DAY_DIR, "test2.txt")) == 6
ex = dataset(os.path.join(DAY_DIR, "test3.txt"), False)
assert ex["answers"][1] == 6, ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"), True)
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], inp["periods"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "haunted-wasteland.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
