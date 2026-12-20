"""Build adder.html: run ../day24.py on the real input and inject every gate with its place in the ripple-carry adder
(bit number and role), the value on every wire for the given x and y, the eight wires day24.py's
rules flag, and the pairing of them that makes a working adder (found with day24.py's own pairings()
and adds()). Both answers are checked against day24.py.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part"))
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "adder.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


from functools import cache


def dataset(path):
    ns, printed = solve(path)
    gates, start, bad = ns["gates"], ns["start"], ns["bad"]
    pairs = next(p for p in ns["pairings"](sorted(bad)) if ns["adds"](ns["swapped"](p)))

    def layout(g):
        @cache
        def bit(w):
            if w[0] in "xy":
                return int(w[1:])
            _, a, b = g[w]
            return max(bit(a), bit(b))
        role = {}
        for out, (op, a, b) in g.items():
            direct = a[0] in "xy"
            role[out] = {"XOR": 0 if direct else 2, "AND": 1 if direct else 3, "OR": 4}[op]
        return {w: [bit(w), role[w]] for w in g}

    fixed = ns["swapped"](pairs)
    values = {}
    value = ns["evaluator"](start, gates)
    for w in list(gates) + list(start):
        values[w] = value(w)
    fixed_value = ns["evaluator"](start, fixed)
    z = ns["number"]("z", value)
    assert str(z) == printed["Part 1"] and ",".join(sorted(bad)) == printed["Part 2"]
    bits = sum(w.startswith("x") for w in start)
    x = sum(start[f"x{i:02d}"] << i for i in range(bits))
    y = sum(start[f"y{i:02d}"] << i for i in range(bits))
    print("input", len(gates), "gates; swaps", pairs, "; z", z, "x+y", x + y)
    return {"gates": {w: list(g) for w, g in gates.items()}, "fixed": {w: list(g) for w, g in fixed.items()},
            "place": layout(gates), "fixedPlace": layout(fixed), "values": values,
            "fixedValues": {w: fixed_value(w) for w in fixed}, "bits": bits, "bad": sorted(bad), "pairs": pairs,
            "x": str(x), "y": str(y), "z": str(z), "answers": [printed["Part 1"], printed["Part 2"]]}


write(dataset(os.path.join(DAY_DIR, "input.txt")))
