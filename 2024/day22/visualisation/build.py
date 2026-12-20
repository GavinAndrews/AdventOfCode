"""Build monkey-market.html: run ../day22.py on the real input and inject the buyers' starting secrets with both answers and
day22.py's best change sequence. The page regenerates the 2000 secrets per buyer itself (it is
quick), totals the bananas for every sequence of four changes, and checks both answers.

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
SCRIPT = os.path.join(DAY_DIR, "day22.py")


def solve(input_path):
    """Run day22.py on input_path (it reads input.txt from the current directory).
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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part"))
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "monkey-market.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import numpy as np


def dataset(path):
    ns, printed = solve(path)
    best = int(ns["totals"].argmax())
    seq = []
    for _ in range(4):
        seq.append(best % 19 - 9)
        best //= 19
    print("input", len(ns["buyers"]), "buyers; best changes", seq[::-1])
    return {"buyers": [int(b) for b in ns["buyers"]], "best": seq[::-1],
            "answers": [int(printed["Part 1"]), int(printed["Part 2"])]}


write(dataset(os.path.join(DAY_DIR, "input.txt")))
