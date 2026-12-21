"""Build mine-cart-madness.html: the track, every cart tick by tick, and the crashes that clear them until one is left.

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
SCRIPT = os.path.join(DAY_DIR, "day13.py")


def solve(input_path):
    """Run day13.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "mine-cart-madness.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day13.py's run() with a trace list: each tick's carts (position and direction) and the
# crash sites. Cart positions are sent as per-tick deltas when there are many ticks.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    lines = [l.rstrip("\n") for l in open(os.path.join(DAY_DIR, name))]
    trace = []
    p1, p2 = fns["run"](lines, trace)
    w = max(len(l) for l in lines)
    crashes = [[t, *c] for t, tick in enumerate(trace) for c in tick["crashes"]]
    # each tick: flat list x, y, dir (0-3 for U D L R)
    dirs = {(0, -1): 0, (0, 1): 1, (-1, 0): 2, (1, 0): 3}
    ticks = [[v for x, y, dx, dy in tick["carts"] for v in (x, y, dirs[(dx, dy)])] for tick in trace]
    return {"track": [l.ljust(w).replace("^", "|").replace("v", "|").replace("<", "-").replace(">", "-") for l in lines],
            "ticks": ticks, "crashes": crashes, "answers": [list(p1) if p1 else None, list(p2) if p2 else None]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == [7, 3] and data["example2"]["answers"][1] == [6, 4]
assert data["input"]["answers"] == [[40, 90], [65, 81]]
print({k: (v["answers"], len(v["ticks"]), len(v["crashes"])) for k, v in data.items()})
write(data)
