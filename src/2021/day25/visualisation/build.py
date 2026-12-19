"""Build sea-cucumbers.html: run ../day25.py on the example and on the real input, and inject into
template.html the starting map and, for every step, how many east-facing and south-facing sea
cucumbers moved, from day25.py's own move().

The page re-runs the herds itself (it is quick) so it can draw any step; it checks its move
counts against these.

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
SCRIPT = os.path.join(DAY_DIR, "day25.py")


def solve(input_path):
    """Run day25.py on input_path (it reads input.txt from the current directory)."""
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
    return ns, int(printed["Part 1"])


def dataset(name, input_path):
    ns, answer = solve(input_path)
    rows, H, W, move = ns["rows"], ns["H"], ns["W"], ns["move"]
    east = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == ">"}
    south = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "v"}
    counts = []
    while True:  # day25.py's step(), keeping the two herds' counts apart
        east, m1 = move(east, south, lambda p: (p[0], (p[1] + 1) % W))
        south, m2 = move(south, east, lambda p: ((p[0] + 1) % H, p[1]))
        counts.append([m1, m2])
        if not m1 + m2:
            break
    assert len(counts) == answer
    print(f"{name}: {H}x{W}, {len(east)} east + {len(south)} south, still after step {answer}")
    return {"name": name, "rows": rows, "counts": counts, "answer": answer}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "sea-cucumbers.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
