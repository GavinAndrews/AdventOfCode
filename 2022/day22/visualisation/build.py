"""Build monkey-map.html: run ../day22.py on the example and on the real input, then walk both parts again one tile at a time
with its own step() to record the route, and inject the map, the routes and its 3D face table (where
each face of the net sits on the cube). The page checks the final passwords and draws the route on
the flat map and folded onto a cube.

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
    out = os.path.join(HERE, "monkey-map.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re


def walk(ns, part):
    i, j, di, dj = ns["i0"], ns["j0"], 0, 1
    path, turns = [i * 1000 + j], []
    for cmd in re.finditer("[0-9]+|L|R", ns["cmds"]):
        c = cmd.group(0)
        if c == "L":
            di, dj = -dj, di
        elif c == "R":
            di, dj = dj, -di
        else:
            for _ in range(int(c)):
                ni, nj, di, dj = ns["step"](part, 1, i, j, di, dj)
                if (ni, nj) == (i, j):
                    break  # a wall
                i, j = ni, nj
                path.append(i * 1000 + j)
        turns.append(len(path) - 1)
    return path, 1000 * (i + 1) + 4 * (j + 1) + [(0, 1), (1, 0), (0, -1), (-1, 0)].index((di, dj))


def dataset(name, path):
    ns, printed = solve(path)
    got = [int(x) for x in printed["lines"][-2:]]
    if name == "example":
        assert got == [6032, 5031], got
    routes = []
    for part in (1, 2):
        p, pw = walk(ns, part)
        assert pw == got[part - 1], (part, pw, got)
        routes.append(p)
    faces = [[i, j] + [[v.x, v.y, v.z] for v in (xyz, di, dj)] for (i, j), (xyz, di, dj) in ns["faces"].items()]
    print(name, got, [len(r) for r in routes])
    return {"name": name, "rows": ns["mp"], "B": ns["B"], "faces": faces, "routes": routes, "answers": got}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
