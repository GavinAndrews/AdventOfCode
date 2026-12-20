"""Build electromagnetic-moat.html: the components as a graph of ports, every bridge counted by length, and the strongest and the
longest bridges traced through it.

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
    out = os.path.join(HERE, "electromagnetic-moat.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day24.py's read_parts(), bridges(), unwind() and solve().
from collections import defaultdict

fns = runpy.run_path(SCRIPT)


def dataset(name):
    parts = fns["read_parts"](os.path.join(DAY_DIR, name))
    count, best = defaultdict(int), {}
    strongest = longest = None
    for length, strength, path in fns["bridges"](parts):
        count[length] += 1
        if strength > best.get(length, -1):
            best[length] = strength
        if strongest is None or strength > strongest[1]:
            strongest = (length, strength, path)
        if longest is None or (length, strength) > longest[:2]:
            longest = (length, strength, path)
    n = max(count) + 1
    answers = list(fns["solve"](parts))
    assert answers == [strongest[1], longest[1]]
    return {"parts": [list(p) for p in parts], "count": [count[i] for i in range(n)], "best": [best[i] for i in range(n)],
            "strongest": fns["unwind"](strongest[2]), "longest": fns["unwind"](longest[2]), "answers": answers}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [31, 19] and data["input"]["answers"] == [2006, 1994]
print(sum(data["input"]["count"]), len(data["input"]["strongest"]), len(data["input"]["longest"]))
write(data)
