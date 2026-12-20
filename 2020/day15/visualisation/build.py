"""Build memory-game.html: run ../day15.py on the example 0,3,6 (test.txt) and on the real input and inject the starting
numbers with its two printed answers. The page plays the game itself (the 2020th number, and the
first 100,000 turns for the picture) and checks part 1; part 2's 30 millionth number is day15.py's.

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
    out = os.path.join(HERE, "memory-game.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    p1 = int(next(l for l in printed["lines"] if l.startswith("Solution1: ")).split(": ")[1])
    p2 = int(next(l for l in printed["lines"] if l.startswith("Solution2: ")).split(": ")[1])
    return {"start": [int(x) for x in open(os.path.join(DAY_DIR, name)).read().strip().split(",")], "answers": [p1, p2]}


ex = dataset("test.txt")
assert ex["answers"] == [436, 175594], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [206, 955], inp["answers"]
print("example", ex["answers"], "input", inp["answers"])
write({"example": ex, "input": inp})
