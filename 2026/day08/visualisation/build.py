"""Build password-trail.html: run ../day08.py on the example and on the real input, and for every password letter record the chain
of positions it was copied from, back to the seed, using the same step formula; each chain's last
letter is checked against day08.py's letter().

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
SCRIPT = os.path.join(DAY_DIR, "day08.py")


def solve(input_path):
    """Run day08.py on input_path (it reads input.txt from the current directory).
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
    printed = dict(line.split(": ", 1) for line in out.getvalue().splitlines() if line.startswith("Part"))
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "password-trail.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


from math import isqrt


def trail(ns, p):
    seed, hops = ns["seed"], []
    L = len(seed)
    while p > L:
        n = (1 + isqrt(8 * (p - L - 1) + 1)) // 2
        i = p - (L + n * (n - 1) // 2) - 1
        src = 2 * n - 1 - i
        hops.append([str(p), n, i, str(src)])  # positions as strings: part 2 passes 2^53
        p = src
    hops.append([str(p), 0, 0, None])
    return hops


def dataset(name, path):
    ns, printed = solve(path)
    out = {"name": name, "seed": ns["seed"], "parts": []}
    for part, first in ((1, ns["start"]), (2, ns["start"] + 100000000000000)):
        trails = [trail(ns, p) for p in range(first, first + ns["length"])]
        word = "".join(ns["seed"][int(t[-1][0]) - 1] for t in trails)
        assert word == ns["password"](first) == printed[f"Part {part}"]
        out["parts"].append({"first": str(first), "trails": trails, "word": word})
    # the first few hundred letters of the string, for the picture
    out["prefix"] = "".join(ns["letter"](p) for p in range(1, 401))
    print(name, [p["word"] for p in out["parts"]], "longest trail", max(len(t) for p in out["parts"] for t in p["trails"]))
    return out


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
