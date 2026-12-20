"""Build handy-haversacks.html: run ../day07.py on both examples and the real input. It builds a networkx DiGraph from each bag to
the bags it holds, with the count on the edge. Its part 1 branch (switched off in the file) walks
the edges in reverse from shiny gold with nx.edge_dfs; the same set is taken here with nx.ancestors.
Part 2 is its recursive cost(), one for the bag plus count times the cost of each bag inside. The
build injects the two sub-graphs around shiny gold (the bags that can hold it, layered by their
longest path down to it, and the bags inside it, with counts) and the answers.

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
SCRIPT = os.path.join(DAY_DIR, "day07.py")


def solve(input_path):
    """Run day07.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "handy-haversacks.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import contextlib as _cl
import networkx as nx


def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    g, gold = ns["graph"], "shiny-gold"
    up = nx.ancestors(g, gold)  # part 1, the same set as day07.py's edge_dfs
    down = nx.descendants(g, gold)
    with _cl.redirect_stdout(io.StringIO()):
        p2 = ns["cost"](gold) - 1
        costs = {n: ns["cost"](n) for n in down | {gold}}
    assert int(printed["lines"][-1]) == p2
    sub_up = g.subgraph(up | {gold})
    layer = {gold: 0}
    for n in reversed(list(nx.topological_sort(sub_up))):  # sinks first, so every child is done
        if n != gold:
            layer[n] = 1 + max(layer[m] for m in sub_up.successors(n))
    sub_down = g.subgraph(down | {gold})
    depth = {gold: 0}
    for n in nx.topological_sort(sub_down):
        for m in sub_down.successors(n):
            depth[m] = max(depth.get(m, 0), depth[n] + 1)
    nice = lambda n: n.replace("-", " ")
    return {
        "bags": g.number_of_nodes(),
        "up": [[nice(n), layer[n]] for n in sorted(up, key=lambda n: (layer[n], n))],
        "upEdges": [[nice(a), nice(b)] for a, b in sub_up.edges()],
        "down": [[nice(n), depth[n], costs[n]] for n in sorted(down, key=lambda n: (depth[n], n))],
        "downEdges": [[nice(a), nice(b), d["count"]] for a, b, d in sub_down.edges(data=True)],
        "answers": [len(up), p2],
    }


ex = dataset("test.txt")
assert ex["answers"] == [4, 32], ex["answers"]
ex2 = dataset("test2.txt")
assert ex2["answers"][1] == 126, ex2["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [208, 1664], inp["answers"]
print("examples", ex["answers"], ex2["answers"], "input", inp["answers"], "layers", max(l for _, l in inp["up"]), "inside", len(inp["down"]))
write({"example": ex, "example2": ex2, "input": inp})
