"""Build the-sum-of-its-parts.html: the step graph, the alphabetical order it is done in alone, and the workers' timeline when five work
together.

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
    out = os.path.join(HERE, "the-sum-of-its-parts.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day07.py's read_steps(), part1() and part2() (which returns each step's start and
# finish); puts each step in a worker lane, and lays the graph out by depth.
import networkx as nx

fns = runpy.run_path(SCRIPT)


def dataset(name, workers, base):
    g = fns["read_steps"](os.path.join(DAY_DIR, name))
    order = fns["part1"](g)
    total, log = fns["part2"](g, workers, base)
    free = [0] * workers
    lanes = []
    for s, start, end in sorted(log, key=lambda e: (e[1], e[0])):
        w = next(i for i in range(workers) if free[i] <= start)
        free[w] = end
        lanes.append([s, start, end, w])
    depth = {}
    for n in nx.topological_sort(g):
        depth[n] = max((depth[p] + 1 for p in g.predecessors(n)), default=0)
    return {"edges": sorted([a, b] for a, b in g.edges), "depth": depth, "order": order, "log": lanes,
            "workers": workers, "base": base, "answers": [order, total]}


data = {"example": dataset("test.txt", 2, 0), "input": dataset("input.txt", 5, 60)}
assert data["example"]["answers"] == ["CABDFE", 15] and data["input"]["answers"] == ["DFOQPTELAYRVUMXHKWSGZBCJIN", 1036]
print({k: (v["answers"], max(v["depth"].values())) for k, v in data.items()})
write(data)
