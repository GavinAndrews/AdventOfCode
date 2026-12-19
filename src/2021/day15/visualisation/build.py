"""Build chiton.html: run ../day15.py on the example and on the real input, run Dijkstra from the
top left over its graph for both parts, and inject into template.html each map's risks, the
lowest total risk to reach every position, and the best path to the bottom right.

Dijkstra settles positions in order of that lowest risk, so the page replays the search by
showing every position whose distance is at most a threshold that rises over time.

Run from anywhere:  python build.py
"""
import base64
import contextlib
import io
import json
import os
import runpy
import shutil
import struct
import tempfile

import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day15.py")


def solve(input_path):
    """Run day15.py on input_path (it reads input.txt from the current directory)."""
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


def part(ns, risk, answer):
    h, w = len(risk), len(risk[0])
    G = ns["grid_graph"](risk)
    pred, dist = nx.dijkstra_predecessor_and_distance(G, (0, 0))
    end = (w - 1, h - 1)
    assert dist[end] == answer
    path, node = [end], end
    while node != (0, 0):
        node = pred[node][0]
        path.append(node)
    path.reverse()
    assert sum(risk[y][x] for x, y in path[1:]) == answer
    flat = [dist[(x, y)] for y in range(h) for x in range(w)]
    assert max(flat) < 1 << 16
    return {
        "w": w, "h": h,
        "risk": "".join(str(v) for row in risk for v in row),
        "dist": base64.b64encode(struct.pack(f"<{len(flat)}H", *flat)).decode(),  # uint16 per position
        "path": [y * w + x for x, y in path],
        "answer": answer,
    }


def dataset(name, input_path):
    ns, answers = solve(input_path)
    parts = [part(ns, ns["risk"], answers[0]), part(ns, ns["full_map"](ns["risk"]), answers[1])]
    print(f"{name}: " + "; ".join(f"part {i + 1} {p['w']}x{p['h']}, lowest risk {p['answer']}, path {len(p['path'])} positions"
                                  for i, p in enumerate(parts)))
    return {"name": name, "parts": parts}


data = {
    "example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
    "input": dataset("input", os.path.join(DAY_DIR, "input.txt")),
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "chiton.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
