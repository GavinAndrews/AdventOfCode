"""Build seating-system.html: run ../day11.py (which solves part 2 only) on the example and on the real input; part 1 is worked
here by the same rules (a seat empties at 4 occupied neighbours; part 2 looks along the 8 lines of
sight to the first seat and empties at 5) and both are checked against the puzzle's 37 / 26 and
day11.txt. The page runs the generations itself and asserts the counts.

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
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "seating-system.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


DIRS = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]


def settle(rows, part):
    h, w = len(rows), len(rows[0])
    g = [list(r) for r in rows]
    nb = {}
    for y in range(h):
        for x in range(w):
            if g[y][x] == ".":
                continue
            out = []
            for dx, dy in DIRS:
                cx, cy = x + dx, y + dy
                while 0 <= cx < w and 0 <= cy < h:
                    if g[cy][cx] != ".":
                        out.append((cx, cy))
                        break
                    if part == 1:
                        break
                    cx, cy = cx + dx, cy + dy
            nb[x, y] = out
    limit, gens = (4 if part == 1 else 5), 0
    while True:
        n = [r[:] for r in g]
        changed = False
        for (x, y), ns in nb.items():
            full = sum(g[b][a] == "#" for a, b in ns)
            if g[y][x] == "L" and full == 0:
                n[y][x], changed = "#", True
            elif g[y][x] == "#" and full >= limit:
                n[y][x], changed = "L", True
        if not changed:
            return sum(r.count("#") for r in g), gens
        g, gens = n, gens + 1


def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    rows = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    p1, g1 = settle(rows, 1)
    p2, g2 = settle(rows, 2)
    assert int(printed["lines"][-1]) == p2
    return {"rows": rows, "answers": [p1, p2], "gens": [g1, g2]}


ex = dataset("test.txt")
assert ex["answers"] == [37, 26], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [2254, 2004], inp["answers"]
print("example", ex, "input", inp["answers"], inp["gens"])
write({"example": ex, "input": inp})
