"""Build packet-scanners.html: the packet crossing the firewall at delay 0 and at the first safe delay, and how each layer's
scanner strikes out delays.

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
    out = os.path.join(HERE, "packet-scanners.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day13.py's read_layers(), caught(), part1() and part2(); the sieve counts how many of the
# delays up to part 2's answer survive as each layer (in order of period) is added.
import numpy as np

fns = runpy.run_path(SCRIPT)


def dataset(name):
    layers = fns["read_layers"](os.path.join(DAY_DIR, name))
    p2 = fns["part2"](layers)
    delays = np.arange(p2 + 1)
    ok = np.ones(p2 + 1, dtype=bool)
    sieve = []
    for d, r in sorted(layers, key=lambda x: x[1]):
        ok &= (delays + d) % (2 * (r - 1)) != 0
        sieve.append([d, r, int(ok.sum())])
    assert sieve[-1][2] == 1 and ok[p2]
    return {"layers": layers, "caught0": [d for d, _ in fns["caught"](layers)], "sieve": sieve, "answers": [fns["part1"](layers), p2]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [24, 10] and data["input"]["answers"] == [1904, 3833504]
write(data)
