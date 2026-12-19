"""Build smoke-basin.html: run ../day09.py on the example and on the real input, and inject into
template.html the heightmap, the low points, which basin each cell is in and how many steps
the flood fill took to reach it from its low point (for the animation).

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import math
import os
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory)."""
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


def dataset(name, input_path):
    ns, answers = solve(input_path)
    heights, lows, basins, neighbours = ns["heights"], ns["low_points"], ns["basins"], ns["neighbours"]
    H, W = max(r for r, _ in heights) + 1, max(c for _, c in heights) + 1
    label, dist = [[-1] * W for _ in range(H)], [[-1] * W for _ in range(H)]
    for b, low in enumerate(lows):  # breadth-first from each low point, inside its basin
        ring, d = [low], 0
        while ring:
            for r, c in ring:
                label[r][c], dist[r][c] = b, d
            ring = list({q for p in ring for q in neighbours(p) if q in basins[b] and dist[q[0]][q[1]] < 0})
            d += 1
    sizes = [len(b) for b in basins]
    assert sum(heights[p] + 1 for p in lows) == answers[0]
    assert math.prod(sorted(sizes)[-3:]) == answers[1]
    assert all(label[r][c] >= 0 for (r, c), h in heights.items() if h != 9)
    print(f"{name}: {H}x{W}, {len(lows)} basins, biggest {sorted(sizes)[-3:]}; answers {answers}")
    return {"name": name, "rows": ["".join(str(heights[r, c]) for c in range(W)) for r in range(H)],
            "lows": lows, "label": label, "dist": dist, "sizes": sizes, "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "smoke-basin.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
