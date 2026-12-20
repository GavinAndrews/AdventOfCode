"""Build lobby-tiles.html: run ../day24.py on the larger example (test2.txt) and on the real input and inject the tile
instructions with its two printed answers (lines '1, N' and '2, N'). The page walks every
instruction on the hex grid itself, using day24.py's MOVEMAP axes, flips the tiles, runs the 100
days of the living art exhibit and checks both counts.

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
SCRIPT = os.path.join(DAY_DIR, "day24.py")


def solve(input_path):
    """Run day24.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "lobby-tiles.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    answers = {k: int(v) for k, v in (l.split(", ") for l in printed["lines"] if l[:3] in ("1, ", "2, "))}
    lines = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    assert ns["MOVEMAP"]["se"] == (1, 1) and ns["MOVEMAP"]["ne"] == (0, -1)  # the page uses these axes
    return {"lines": lines, "answers": [answers["1"], answers["2"]]}


ex = dataset("test2.txt")
assert ex["answers"] == [10, 2208], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [427, 3837], inp["answers"]
print("example", ex["answers"], "input", inp["answers"])
write({"example": ex, "input": inp})
