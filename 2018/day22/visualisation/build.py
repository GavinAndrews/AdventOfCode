"""Build mode-maze.html: the cave's rocky, wet and narrow regions, the risk of the rectangle up to the target, and the
fastest rescue route with its tool changes.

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
SCRIPT = os.path.join(DAY_DIR, "day22.py")


def solve(input_path):
    """Run day22.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "mode-maze.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day22.py runs at module level on input.txt. This executes its definitions (the source up to
# where it reads the input) for each file, and runs its two steps. networkx's
# dijkstra_path_length is wrapped so the route is recorded too (dijkstra_path on the same graph).
import networkx as nx

src = open(SCRIPT, encoding="utf-8").read()
src = src[:src.index('depth, target = get_cave("input.txt")')]


class Recorder:
    """Stands in for the networkx module inside day22.py: the same Graph, and a
    dijkstra_path_length that also keeps the path it measured."""
    Graph = nx.Graph
    path = None

    def dijkstra_path_length(self, graph, a, b):
        Recorder.path = nx.dijkstra_path(graph, a, b)
        return nx.dijkstra_path_length(graph, a, b)


def dataset(name):
    g = {"__name__": "day22"}
    exec(compile(src, SCRIPT, "exec"), g)
    g["nx"] = Recorder()
    depth, target = g["get_cave"](os.path.join(DAY_DIR, name))
    g["target"] = target  # generate_grid() reads the target from the module's globals
    grid = g["generate_grid"](depth, target)
    risk = sum(v[2] for v in grid.values())
    corner = (target[0] + 100, target[1] + 100)
    types = {c: v[2] for c, v in g["generate_grid"](depth, corner).items()}
    minutes = g["dijkstra"](types, corner, target)
    path = Recorder.path
    # trim the map to where the route goes, plus a margin
    w = min(corner[0], max(max(p[0] for p in path), target[0]) + 8) + 1
    h = min(corner[1], max(max(p[1] for p in path), target[1]) + 8) + 1
    rows = ["".join(".=|"[types[(x, y)]] for x in range(w)) for y in range(h)]
    return {"depth": depth, "target": list(target), "rows": rows, "path": [list(p) for p in path],
            "answers": [risk, minutes]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [114, 45], data["example"]["answers"]
assert data["input"]["answers"] == [6318, 1075], data["input"]["answers"]
print({k: (v["answers"], len(v["rows"][0]), len(v["rows"]), len(v["path"])) for k, v in data.items()})
write(data)
