"""Build circuits.html: run ../day08.py on the example and on the real input, then connect pairs closest first with a union-
find (Kruskal's algorithm, the puzzle's own process) and inject the boxes and every connection that
joined two circuits, with its place in the closest-first order. Part 1 (after PAIRS connections) and
part 2 (the last join) are checked against day08.py.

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
SCRIPT = os.path.join(DAY_DIR, "day08.py")


def solve(input_path):
    """Run day08.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "circuits.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


from math import prod


def dataset(name, path):
    ns, printed = solve(path)
    boxes, pairs_n = ns["boxes"], ns["PAIRS"]
    index = {b: i for i, b in enumerate(boxes)}
    order = sorted(ns["pairs"], key=ns["dist2"])
    parent = list(range(len(boxes)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    joins, p1 = [], None
    for rank, (a, b) in enumerate(order):
        if rank == pairs_n:
            roots = [find(i) for i in range(len(boxes))]
            p1 = prod(sorted((roots.count(r) for r in set(roots)), reverse=True)[:3])
        ra, rb = find(index[a]), find(index[b])
        if ra != rb:
            parent[ra] = rb
            joins.append([index[a], index[b], rank])
            if len(joins) == len(boxes) - 1:
                break
    last = joins[-1]
    assert str(p1) == printed["Part 1"] and str(boxes[last[0]][0] * boxes[last[1]][0]) == printed["Part 2"]
    print(name, len(boxes), "boxes; last join is pair number", last[2] + 1)
    return {"name": name, "boxes": boxes, "joins": joins, "pairs": pairs_n,
            "answers": [int(printed["Part 1"]), int(printed["Part 2"])]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
