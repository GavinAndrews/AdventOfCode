"""Build reactor.html: run ../day11.py, lay its device graph out in topological layers, and inject
into template.html the path counting for both parts: the order day11.py fills in "paths to the
target" (reverse topological), and how many of the counted paths pass through every device and
connection.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile

import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory)."""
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
    printed = dict(line.split(": ") for line in out.getvalue().splitlines())
    return ns, [int(printed["Part 1"]), int(printed["Part 2"])]


def layout(G):
    """x = topological generation; y = order within it, from a few barycentre sweeps so
    connected devices sit near each other and lines cross less."""
    gens = [sorted(g) for g in nx.topological_generations(G)]
    pos = {n: (x, y) for x, g in enumerate(gens) for y, n in enumerate(g)}
    for sweep in range(12):
        forward = sweep % 2 == 0
        for x in range(1, len(gens)) if forward else range(len(gens) - 2, -1, -1):
            def bary(n):
                nb = list(G.predecessors(n) if forward else G.successors(n))
                return sum(pos[m][1] / len(gens[pos[m][0]]) for m in nb) / len(nb) if nb else pos[n][1] / len(gens[x])
            gens[x].sort(key=bary)
            for y, n in enumerate(gens[x]):
                pos[n] = (x, y)
    return gens, pos


def tables(G, order, source, target):
    """Paths from source to every node, and from every node to target."""
    frm = {n: 0 for n in G}
    frm[source] = 1
    for n in order:
        for m in G.successors(n):
            frm[m] += frm[n]
    to = {n: 0 for n in G}
    to[target] = 1
    for n in reversed(order):
        if n != target:
            to[n] = sum(to[m] for m in G.successors(n))
    return frm, to


def dataset(name, input_path):
    ns, answers = solve(input_path)
    G, count_paths = ns["G"], ns["count_paths"]
    order = list(nx.topological_sort(G))
    gens, pos = layout(G)
    names = order
    index = {n: i for i, n in enumerate(names)}
    edges = [(index[u], index[v]) for u, v in G.edges]

    def mode(title, stops, answer):
        """stops: the devices the path must visit in order, e.g. svr, fft, dac, out.
        Each segment between two stops is one count_paths pass."""
        seg_totals = [count_paths(a, b) for a, b in zip(stops, stops[1:])]
        total = 1
        for t in seg_totals:
            total *= t
        assert total == answer, (title, total, answer)
        node_through = {n: 0 for n in G}
        edge_through = [0] * len(edges)
        passes = []
        for k, (a, b) in enumerate(zip(stops, stops[1:])):
            frm, to = tables(G, order, a, b)
            assert to[a] == seg_totals[k] == frm[b]
            others = 1
            for j, t in enumerate(seg_totals):
                if j != k:
                    others *= t
            # The pass day11.py runs for this segment, shown only on devices that lie on it
            # (reachable from a and able to reach b); it fills paths-to-b in reverse order.
            on = [n for n in reversed(order) if frm[n] and to[n]]
            passes.append({"from": a, "to": b, "total": str(seg_totals[k]),
                           "steps": [[index[n], str(to[n])] for n in on]})
            for n in on:
                if n != b or k == len(stops) - 2:  # a stop between segments is counted once
                    node_through[n] += frm[n] * to[n] * others
            for e, (u, v) in enumerate(edges):
                edge_through[e] += frm[names[u]] * to[names[v]] * others
        assert node_through[stops[0]] == total and node_through[stops[-1]] == total
        return {"title": title, "stops": stops, "total": str(total), "passes": passes,
                "through": [str(node_through[n]) for n in names],
                "edgeThrough": [str(t) for t in edge_through]}

    modes = []
    if "you" in G:
        modes.append(mode("part1", ["you", "out"], answers[0]))
    if "svr" in G:
        modes.append(mode("part2", ["svr", "fft", "dac", "out"], answers[1])
                     if nx.has_path(G, "fft", "dac") else
                     mode("part2", ["svr", "dac", "fft", "out"], answers[1]))
    print(f"{name}: {len(names)} devices, {len(edges)} connections, {len(gens)} layers; "
          + ", ".join(f"{m['title']} {int(m['total']):,} via {'-'.join(m['stops'])}" for m in modes))
    return {"name": name, "names": names, "x": [pos[n][0] for n in names], "y": [pos[n][1] for n in names],
            "layer": [len(g) for g in gens], "edges": edges, "modes": modes, "answers": answers}


data = {
    "example1": dataset("example1", os.path.join(DAY_DIR, "test.txt")),
    "example2": dataset("example2", os.path.join(DAY_DIR, "test2.txt")),
    "input": dataset("input", os.path.join(DAY_DIR, "input.txt")),
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "reactor.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
