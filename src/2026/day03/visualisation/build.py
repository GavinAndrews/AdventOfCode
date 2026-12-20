"""Build foggy-forest.html: run ../day03.py on the example and on the real input and inject the map with every square of four
trees (corners in order round the square), found the same way as day03.py's count_squares(); the
counts are checked against its answers.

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
SCRIPT = os.path.join(DAY_DIR, "day03.py")


def solve(input_path):
    """Run day03.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "foggy-forest.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


from itertools import combinations


def squares(trees):
    found = {}
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx, dy = x2 - x1, y2 - y1
        for px, py in ((-dy, dx), (dy, -dx)):
            a, b = (x1 + px, y1 + py), (x2 + px, y2 + py)
            if a in trees and b in trees:
                ring = [(x1, y1), (x2, y2), b, a]  # in order round the square
                found.setdefault(tuple(sorted(ring)), ring)
    return list(found.values())


def dataset(name, path):
    ns, printed = solve(path)
    sq = squares(ns["trees"])
    upright = [s for s in sq if s[0][0] == s[1][0] or s[0][1] == s[1][1]]
    assert [str(len(upright)), str(len(sq))] == printed["lines"][-2:]
    print(name, len(ns["trees"]), "trees", len(upright), "upright", len(sq), "squares")
    return {"name": name, "rows": [l for l in ns["lines"] if l], "squares": sq}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
