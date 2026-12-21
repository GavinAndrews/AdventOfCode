"""Build oxygen-system.html: the repair droid's wall-following exploration, the shortest path to the oxygen system, and the
oxygen spreading minute by minute.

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
SCRIPT = os.path.join(DAY_DIR, "day15.py")


def solve(input_path):
    """Run day15.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "oxygen-system.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day15.py's explore() with a trail (every tile the droid stands on, backtracking
# included) and distances() for the shortest path and the minute oxygen reaches each tile.
fns = runpy.run_path(SCRIPT)


def analyse(tiles, start, target):
    dist = fns["distances"](tiles, start) if start else None
    path = None
    if start:
        p, path = target, [target]
        while p != start:  # walk back down the distances
            p = next(q for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))
                     if dist.get(q) == dist[p] - 1)
            path.append(p)
        path.reverse()
    minute = fns["distances"](tiles, target)
    xs = [p[0] for p in tiles]
    ys = [p[1] for p in tiles]
    x0, y0 = min(xs), min(ys)
    grid = ["".join(tiles.get((x, y), " ") for x in range(x0, max(xs) + 1)) for y in range(y0, max(ys) + 1)]
    sh = lambda p: [p[0] - x0, p[1] - y0]
    answers = [len(path) - 1 if path else None, max(minute.values())]
    assert answers == list(fns["solve"](tiles, start))
    return {"grid": grid, "start": sh(start) if start else None, "target": sh(target),
            "path": [sh(p) for p in path] if path else None,
            "minute": [[*sh(p), t] for p, t in minute.items()], "answers": answers}


lines = [l.rstrip("\n") for l in open(os.path.join(DAY_DIR, "test.txt"))]
tiles = {(x, y): c for y, l in enumerate(lines) for x, c in enumerate(l) if c in "#.O"}
ex = analyse(tiles, None, next(p for p, c in tiles.items() if c == "O"))
assert ex["answers"][1] == 4, ex["answers"]

memory = fns["build_memory"](os.path.join(DAY_DIR, "input.txt"))
trail = []
tiles = fns["explore"](memory, trail)
target = next(p for p, c in tiles.items() if c == "O")
inp = analyse(tiles, (0, 0), target)
x0 = min(p[0] for p in tiles)
y0 = min(p[1] for p in tiles)
inp["trail"] = [[x - x0, y - y0] for x, y in trail]
assert inp["answers"] == [214, 344], inp["answers"]
print("example", ex["answers"], "input", inp["answers"], len(trail), "moves")
write({"example": ex, "input": inp})
