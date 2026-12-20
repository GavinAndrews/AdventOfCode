"""Build all-in-a-single-night.html: every place and distance, the shortest and the longest route through them all, and how all the
routes' lengths spread.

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
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "all-in-a-single-night.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
read_graph, routes = sol["read_graph"], sol["routes"]


def dataset(path, label):
    g = read_graph(path)
    places = sorted(g.nodes)
    rs = routes(g)
    lo, hi = min(rs), max(rs)
    return {"label": label, "places": places, "d": [[g[a][b]["weight"] if a != b else 0 for b in places] for a in places],
            "short": [places.index(p) for p in lo[1]], "long": [places.index(p) for p in hi[1]],
            "answers": [lo[0], hi[0]], "lengths": sorted(r[0] for r in rs)}


data = {"example": dataset(os.path.join(DAY_DIR, "test.txt"), "Example"), "input": dataset(os.path.join(DAY_DIR, "input.txt"), "Your places")}
assert data["example"]["answers"] == [605, 982] and data["input"]["answers"] == [207, 804]
write(data)
