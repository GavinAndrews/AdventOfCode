"""Build planet-of-discord.html: the 5x5 grid of bugs to its first repeated layout, and the recursive grids minute by minute.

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
    out = os.path.join(HERE, "planet-of-discord.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The page replays both parts itself; this hands it the starting grids and day24.py's answers
# (its functions, called directly) to check against.
fns = runpy.run_path(SCRIPT)


def dataset(name, minutes):
    bugs = fns["read"](os.path.join(DAY_DIR, name))
    rows = ["".join("#" if (r, c) in bugs else "." for c in range(5)) for r in range(5)]
    seen, grid, n = set(), sum(1 << (r * 5 + c) for r, c in bugs), 0
    return {"grid": rows, "minutes": minutes,
            "answers": [fns["part1"](bugs), fns["part2"](bugs, minutes)]}


ex = dataset("test.txt", 10)
assert ex["answers"] == [2129920, 99], ex["answers"]
inp = dataset("input.txt", 200)
assert inp["answers"] == [1113073, 1928], inp["answers"]
print("example", ex["answers"], "input", inp["answers"])
write({"example": ex, "input": inp})
