"""Build timing-is-everything.html: the spinning discs, the capsule falling through them at the right moment, and the times that pass
each disc in turn.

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
    out = os.path.join(HERE, "timing-is-everything.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day15.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: disc d (counting from 1) is reached at time t + d, and the capsule passes it when
# (start + t + d) % size == 0; try t = 0, 1, 2, ... until every disc lines up. Part 2 adds a disc
# of 11 positions starting at 0. The answers are checked against Day15Test.kt's expected values. For
# the page this also records the sieve: the first time passing discs 1..k, and the step it repeats at.
import re
from math import lcm


def read_discs(name):
    return [tuple(map(int, re.findall(r"\d+", l)))[:2] + (int(re.findall(r"\d+", l)[-1]),)
            for l in open(os.path.join(DAY_DIR, name)) if l.strip()]


def passes(discs, t):
    return all((start + t + d) % size == 0 for d, size, start in discs)


def solve(discs):
    t = 0
    while not passes(discs, t):
        t += 1
    return t


def sieve(discs):
    t, step, out = 0, 1, []
    for d, size, start in discs:
        while (start + t + d) % size:
            t += step
        step = lcm(step, size)
        out.append([t, step])
    return out


def dataset(discs, label):
    return {"label": label, "discs": [list(x) for x in discs], "sieve": sieve(discs), "answer": solve(discs)}


ex, inp = read_discs("test.txt"), read_discs("input.txt")
data = {"example": dataset(ex, "Example"), "input": dataset(inp, "Part 1"),
        "input2": dataset(inp + [(len(inp) + 1, 11, 0)], "Part 2: an extra disc of 11")}
assert data["example"]["answer"] == 5 and data["input"]["answer"] == 121834 and data["input2"]["answer"] == 3208099
assert all(v["sieve"][-1][0] == v["answer"] for v in data.values())
write(data)
