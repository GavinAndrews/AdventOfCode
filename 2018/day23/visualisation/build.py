"""Build experimental-emergency-teleportation.html: the nanobots, the strongest one's range, and part 2's box search closing in on the point most of
them reach.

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
SCRIPT = os.path.join(DAY_DIR, "day23.py")


def solve(input_path):
    """Run day23.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "experimental-emergency-teleportation.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day23.py's part1() and best_point(), passing a list so best_point() records every box
# it pops off its heap (lowest corner, size, bots reaching it).
fns = runpy.run_path(SCRIPT)


def dataset(name):
    bots = fns["read_bots"](os.path.join(DAY_DIR, name))
    steps = []
    point, count, d = fns["best_point"](bots, steps)
    strongest = max(range(len(bots)), key=lambda i: bots[i][3])
    return {"bots": [list(b) for b in bots], "strongest": strongest, "steps": [[list(lo), s, c] for lo, s, c in steps],
            "point": list(point), "count": count, "answers": [fns["part1"](bots), d]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 7 and data["example2"]["answers"][1] == 36
assert data["input"]["answers"] == [491, 60474080], data["input"]["answers"]
print({k: (v["answers"], v["count"], len(v["steps"])) for k, v in data.items()})
write(data)
