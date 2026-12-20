"""Build some-assembly-required.html: the whole circuit in layers, the order the recursion works out each wire, and which wires part 2's
override changes.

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
SCRIPT = os.path.join(DAY_DIR, "day07.py")


def solve(input_path):
    """Run day07.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "some-assembly-required.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import sys

sol = runpy.run_path(SCRIPT)
read_wires, circuit = sol["read_wires"], sol["circuit"]
sys.setrecursionlimit(10000)


def dataset(wires, target, override, label, everything=False):
    names = sorted(wires)
    idx = {n: i for i, n in enumerate(names)}
    deps = {n: [t for t in wires[n] if t in wires] for n in names}
    depth = {}

    def d(n):
        if n not in depth:
            depth[n] = 1 + max((d(m) for m in deps[n]), default=-1)
        return depth[n]

    for n in names:
        d(n)
    # the order the recursive evaluation finishes each wire
    order, seen = [], set()

    def visit(n):
        if n in seen:
            return
        seen.add(n)
        for m in deps[n]:
            visit(m)
        order.append(idx[n])

    visit(target)
    if everything:  # the example asks for every wire, not just those a needs
        for n in names:
            visit(n)
    s1 = circuit(wires)
    v1 = {n: s1(n) for n in names}
    out = {"label": label, "names": names, "ops": [" ".join(wires[n]) for n in names], "deps": [[idx[m] for m in deps[n]] for n in names],
           "depth": [depth[n] for n in names], "order": order, "v1": [v1[n] for n in names], "target": idx[target]}
    if override:
        w2 = {**wires, override: [str(v1[target])]}
        s2 = circuit(w2)
        out["v2"] = [s2(n) for n in names]
        out["override"] = idx[override]
    return out


ex = read_wires(os.path.join(DAY_DIR, "test.txt"))
ex["out"] = ["d", "OR", "h"]  # the example has no wire a; one extra wire joins it up
inp = read_wires(os.path.join(DAY_DIR, "input.txt"))
data = {"example": dataset(ex, "out", None, "Example", everything=True), "input": dataset(inp, "a", "b", "Your circuit")}
d = data["input"]
assert d["v1"][d["target"]] == 3176 and d["v2"][d["target"]] == 14710
assert data["example"]["v1"][data["example"]["names"].index("h")] == 65412
write(data)
