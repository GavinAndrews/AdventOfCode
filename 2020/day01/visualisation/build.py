"""Build report-repair.html: run ../day01.py on the example (test.txt) and on the real input; it prints the pair 'x y product'
and then the triple 'x y z product', the first in itertools.combinations order that adds up to 2020.
The numbers, the pair, the triple and how many combinations it tried before each are injected.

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
SCRIPT = os.path.join(DAY_DIR, "day01.py")


def solve(input_path):
    """Run day01.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "report-repair.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import itertools


def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    pair = list(map(int, printed["lines"][0].split()))
    triple = list(map(int, printed["lines"][1].split()))
    nums = ns["numbers"]
    tries = [next(k for k, c in enumerate(itertools.combinations(nums, n), 1) if sum(c) == 2020) for n in (2, 3)]
    return {"nums": nums, "pair": pair[:2], "triple": triple[:3], "tries": tries, "answers": [pair[2], triple[3]]}


ex = dataset("test.txt")
assert ex["answers"] == [514579, 241861950], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [898299, 143933922], inp["answers"]
print("example", ex["answers"], ex["tries"], "input", inp["answers"], inp["tries"], len(inp["nums"]))
write({"example": ex, "input": inp})
