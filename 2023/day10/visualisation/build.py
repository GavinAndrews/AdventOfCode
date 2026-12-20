"""Build pipe-maze.html: load ../day10.py and call its read, loop, part1 and part2 on the two examples
and on the real input. The tiles inside the loop are found here by crossing the loop along each row
(inside after an odd number of crossings, counting |, L and J as crossings), and their number is
checked against day10.py's part 2, which uses the shoelace formula and Pick's theorem instead. The
page walks the loop, recounts the enclosed tiles and checks both answers.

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
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "pipe-maze.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




NS = runpy.run_path(SCRIPT)


def inside_tiles(rows, tiles):
    on = set(tiles)
    start, pipe = NS["start_pipe"](rows)
    grid = [list(row) for row in rows]
    grid[start[0]][start[1]] = pipe
    inside = []
    for r, row in enumerate(grid):
        crossings = 0
        for c, ch in enumerate(row):
            if (r, c) in on:
                crossings += ch in "|LJ"  # a crossing for a ray just above the tile centre
            elif crossings % 2:
                inside.append([r, c])
    return inside


def dataset(name, path):
    rows = NS["read"](path)
    tiles = NS["loop"](rows)
    got = [NS["part1"](rows), NS["part2"](rows)]
    inside = inside_tiles(rows, tiles)
    assert len(inside) == got[1] and len(tiles) == 2 * got[0]
    print(name, got)
    return {"name": name, "rows": rows, "loop": sorted([r, c] for r, c in tiles), "inside": inside, "answers": got}


ex = dataset("example", os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"][0] == 4
ex2 = dataset("example2", os.path.join(DAY_DIR, "test2.txt"))
assert ex2["answers"][0] == 8
write({"example": ex, "example2": ex2, "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
