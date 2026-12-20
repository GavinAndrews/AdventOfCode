"""Build dueling-generators.html: the generators' first values in binary, and where in the 40 million (and 5 million) pairs the judge
finds a match.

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
    out = os.path.join(HERE, "dueling-generators.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day15.py's read_starts(), stream(), judge(), part1() and part2(); the match positions come from
# the same streams the judge compares.
import numpy as np

fns = runpy.run_path(SCRIPT)
FA, FB = fns["FACTOR_A"], fns["FACTOR_B"]


def dataset(name):
    a0, b0 = fns["read_starts"](os.path.join(DAY_DIR, name))
    out = {"starts": [a0, b0]}
    for key, n, ma, mb in (("p1", fns["N1"], 1, 1), ("p2", fns["N2"], 4, 8)):
        a, b = fns["stream"](a0, FA, n, ma), fns["stream"](b0, FB, n, mb)
        hits = np.nonzero((a & 0xFFFF) == (b & 0xFFFF))[0]
        assert len(hits) == fns["judge"](a, b)
        out[key] = {"n": n, "first": [[int(x), int(y)] for x, y in zip(a[:6], b[:6])], "hits": hits.tolist()}
    out["answers"] = [fns["part1"](a0, b0), fns["part2"](a0, b0)]
    assert out["answers"] == [len(out["p1"]["hits"]), len(out["p2"]["hits"])]
    return out


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [588, 309] and data["input"]["answers"] == [650, 336]
write(data)
