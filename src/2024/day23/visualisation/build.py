"""Build lan-party.html: run ../day23.py on the real input and inject the network with a spring layout (networkx, fixed
seed), the triangles that include a computer starting with t (part 1) and the largest clique (part
2), both checked against day23.py.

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
SCRIPT = os.path.join(DAY_DIR, "day23.py")


def solve(input_path):
    """Run day23.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "lan-party.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import networkx as nx
import numpy as np


def layout(n, edges, steps=300, seed=23):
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
    ns, printed = solve(path)
    lan = ns["lan"]
    names = sorted(lan)
    index = {n: i for i, n in enumerate(names)}
    pos = dict(zip(names, layout(len(names), [(index[a], index[b]) for a, b in lan.edges])))
    triangles = []
    for clique in nx.enumerate_all_cliques(lan):
        if len(clique) > 3:
            break
        if len(clique) == 3 and any(n.startswith("t") for n in clique):
            triangles.append(sorted(index[n] for n in clique))
    party = sorted(max(nx.find_cliques(lan), key=len))
    assert str(len(triangles)) == printed["Part 1"] and ",".join(party) == printed["Part 2"]
    print("input", len(names), "computers", lan.number_of_edges(), "links", len(triangles), "t-triangles")
    return {"names": names, "pos": [[round(float(pos[n][0]), 4), round(float(pos[n][1]), 4)] for n in names],
            "edges": [[index[a], index[b]] for a, b in lan.edges], "triangles": triangles,
            "party": [index[n] for n in party], "answers": [len(triangles), printed["Part 2"]]}


write(dataset(os.path.join(DAY_DIR, "input.txt")))
