"""Build it-hangs-in-the-balance.html: the packages split into equal groups, the smallest front group with the least quantum entanglement,
and the runners-up.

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
    out = os.path.join(HERE, "it-hangs-in-the-balance.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import itertools
import math

sol = runpy.run_path(SCRIPT)
best, read_weights = sol["best"], sol["read_weights"]


def dataset(weights, groups, label):
    trace = []
    qe, parts = best(weights, groups, trace)
    target = sum(weights) // groups
    k = len(parts[0])
    cands = sorted((math.prod(c), list(c)) for c in itertools.combinations(weights, k) if sum(c) == target)[:12]
    return {"label": label, "groups": groups, "weights": weights, "target": target, "parts": parts, "qe": qe,
            "trace": trace, "candidates": [[q, c] for q, c in cands]}


ex, inp = read_weights(os.path.join(DAY_DIR, "test.txt")), read_weights(os.path.join(DAY_DIR, "input.txt"))
data = {"example": dataset(ex, 3, "Example: 3 groups"), "example2": dataset(ex, 4, "Example: 4 groups"),
        "input": dataset(inp, 3, "Part 1: 3 groups"), "input2": dataset(inp, 4, "Part 2: 4 groups")}
assert [data[k]["qe"] for k in data] == [99, 44, 11846773891, 80393059]
write(data)
