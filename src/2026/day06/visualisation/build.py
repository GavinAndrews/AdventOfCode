"""Build grid.html: run ../day06.py, then inject every light's unfolded and oriented
coordinates into template.html.

Run from anywhere:  python build.py
"""
import json
import os
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026

os.chdir(DAY_DIR)  # day06.py reads input.txt from the current directory
ns = runpy.run_path("day06.py")
graph, place, unfold = ns["graph"], ns["place"], ns["unfold"]

coords = unfold(graph)
ids = sorted(graph)
index = {light: i for i, light in enumerate(ids)}

# Recover which flip/rotation `orient` chose, so the page can animate it.
for a, b, c, d in ns["ORIENTATIONS"]:
    x, y = coords[1]
    sx, sy = place(1)[0] - (a * x + b * y), place(1)[1] - (c * x + d * y)
    if all(place(l) == (a * coords[l][0] + b * coords[l][1] + sx,
                        c * coords[l][0] + d * coords[l][1] + sy) for l in ids):
        matrix, shift = [a, b, c, d], [sx, sy]
        break

data = {
    "side": int(round(len(ids) ** 0.5)),
    "ids": ids,
    "raw": [list(coords[l]) for l in ids],
    "edges": [[index[u], index[v]] for u, v in graph.edges],
    "matrix": matrix,
    "shift": shift,
    "middle": ns["middle_light"](graph),
    "anchors": {str(k): list(v) for k, v in ANCHORS.items()},
    "target": TARGET,
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
with open(os.path.join(HERE, "grid.html"), "w", encoding="ascii", newline="\n") as f:
    f.write(html)
print("wrote", os.path.join(HERE, "grid.html"))
