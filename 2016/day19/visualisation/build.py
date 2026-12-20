"""Build an-elephant-named-joseph.html: small circles of elves stealing presents round the table, and the winner for every circle size under
both rules.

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
SCRIPT = os.path.join(DAY_DIR, "day19.py")


def solve(input_path):
    """Run day19.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "an-elephant-named-joseph.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day19.py's read_elves(), josephus(), across() and slow(); slow()'s trace hook gives each theft,
# for the small circles the page plays out.
fns = runpy.run_path(SCRIPT)
small = {}
for n in range(2, 42):
    small[n] = {}
    for rule in ("left", "across"):
        thefts = []
        win = fns["slow"](n, rule, lambda a, b: thefts.append([a, b]))
        small[n][rule] = {"thefts": thefts, "winner": win}
curve = {"left": [fns["josephus"](n) for n in range(1, 301)], "across": [fns["across"](n) for n in range(1, 301)]}
elves = fns["read_elves"](os.path.join(DAY_DIR, "input.txt"))
ex = fns["read_elves"](os.path.join(DAY_DIR, "test.txt"))
data = {"input": {"small": small, "curve": curve, "example": ex, "n": elves,
                  "answers": [fns["josephus"](elves), fns["across"](elves)]}}
assert small[ex]["left"]["winner"] == 3 and small[ex]["across"]["winner"] == 2
assert data["input"]["answers"] == [1808357, 1407007]
write(data)
