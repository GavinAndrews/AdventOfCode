"""Build chronal-coordinates.html: the areas closest to each coordinate, which ones run off for ever, and the region close to all of
them.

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
SCRIPT = os.path.join(DAY_DIR, "day06.py")


def solve(input_path):
    """Run day06.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "chronal-coordinates.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day06.py's read_points() and solve(), and repeats its per-cell distance check over the
# bounding box to colour the areas: each cell's owner (one character, '.' for a tie) and, run-
# length encoded, whether its total distance is under the limit.
fns = runpy.run_path(SCRIPT)


def dataset(name, limit):
    pts = fns["read_points"](os.path.join(DAY_DIR, name))
    p1, p2 = fns["solve"](pts, limit)
    xs, ys = [x for x, _ in pts], [y for _, y in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    own, mask = [], []
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            d = [abs(x - px) + abs(y - py) for px, py in pts]
            b = min(d)
            own.append(chr(48 + d.index(b)) if d.count(b) == 1 else ".")
            mask.append("1" if sum(d) < limit else "0")
    runs, i, m = [], 0, "".join(mask)
    while i < len(m):  # lengths of alternating runs, starting with '0'
        j = i
        while j < len(m) and m[j] == m[i]:
            j += 1
        runs.append(j - i)
        i = j
    if m[0] == "1":
        runs.insert(0, 0)
    return {"points": [[x - x0, y - y0] for x, y in pts], "w": x1 - x0 + 1, "h": y1 - y0 + 1, "owner": "".join(own),
            "region": runs, "limit": limit, "answers": [p1, p2]}


data = {"example": dataset("test.txt", 32), "input": dataset("input.txt", 10_000)}
assert data["example"]["answers"] == [17, 16] and data["input"]["answers"] == [3401, 49327]
print({k: (v["answers"], v["w"], v["h"]) for k, v in data.items()})
write(data)
