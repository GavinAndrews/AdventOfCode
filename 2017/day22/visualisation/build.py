"""Build sporifica-virus.html: the virus carrier's 10,000 bursts of part 1, replayed, and the infection spreading over part 2's ten
million bursts.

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
    out = os.path.join(HERE, "sporifica-virus.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day22.py's read_grid() and bursts() with PART1 and PART2. Part 1 is small enough for the page
# to replay from the starting grid; for part 2, bursts()' trace hook takes 20 snapshots, binned
# into 4 x 4 blocks of infected-node counts, plus the final grid at full resolution.
import re

fns = runpy.run_path(SCRIPT)
B = 4


def rle(s):
    return "".join(f"{len(m[0])}{m[1]}" if len(m[0]) > 1 else m[1] for m in re.finditer(r"(.)\1*", s))


def dataset(name):
    grid = fns["read_grid"](os.path.join(DAY_DIR, name))
    start, middle = grid
    p1 = fns["bursts"](grid, 10_000, fns["PART1"])
    n2 = 10_000_000
    shots, counts = [], []
    k = [0]
    final = {}

    def trace(pos, nodes):
        if k[0] % (n2 // 20) == 0:
            shots.append(dict(nodes))
        if k[0] % (n2 // 400) == 0:
            counts.append(sum(v == "#" for v in nodes.values()))
        k[0] += 1
        if k[0] == n2:
            final["nodes"] = nodes

    p2 = fns["bursts"](grid, n2, fns["PART2"], trace)
    nodes = final["nodes"]
    allpos = [p for s in shots + [nodes] for p in s]
    r0, r1 = min(p[0] for p in allpos), max(p[0] for p in allpos)
    c0, c1 = min(p[1] for p in allpos), max(p[1] for p in allpos)
    r0, c0 = r0 - (r0 % B), c0 - (c0 % B)
    rows, cols = (r1 - r0) // B + 1, (c1 - c0) // B + 1
    binned = []
    for s in shots:
        cnt = [0] * (rows * cols)
        for (r, c), v in s.items():
            if v == "#":
                cnt[(r - r0) // B * cols + (c - c0) // B] += 1
        binned.append(rle("".join(str(min(9, round(x * 9 / (B * B)))) for x in cnt)))
    H, W = r1 - r0 + 1, c1 - c0 + 1
    full = [["."] * W for _ in range(H)]
    for (r, c), v in nodes.items():
        full[r - r0][c - c0] = v
    return {"start": [[r, c] for r, c in start], "middle": list(middle), "size": [max(r for r, _ in start) + 1 if start else 3, 0],
            "origin": [r0, c0], "bins": [rows, cols, B], "shots": binned, "final": rle("".join("".join(r) for r in full)), "dims": [H, W],
            "counts": counts, "every": n2 // 400, "answers": [p1, p2]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [5587, 2511944] and data["input"]["answers"] == [5565, 2511978]
write(data)
