"""Build keypads.html: run ../day21.py on the example and on the real input and inject, for every code, one cheapest press
sequence at each level for part 1 (expanded with day21.py's orders() and cost()), and the fewest
presses for 0 to 25 arrow-keypad robots. The page replays your presses through the chain of robots
and checks they type the code.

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
SCRIPT = os.path.join(DAY_DIR, "day21.py")


def solve(input_path):
    """Run day21.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "keypads.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    cost, orders, NUMERIC, ARROWS = ns["cost"], ns["orders"], ns["NUMERIC"], ns["ARROWS"]

    def expand(seq, depth, numeric):
        """One cheapest string of presses one level up that makes this level type seq."""
        out = ""
        for a, b in zip("A" + seq, seq):
            pad = NUMERIC if numeric else ARROWS
            out += min(orders(pad, a, b), key=lambda m: sum(cost(x, y, depth - 1) for x, y in zip("A" + m, m)))
        return out

    codes = []
    for code in ns["codes"]:
        levels = [code]
        for depth in (3, 2, 1):
            levels.append(expand(levels[-1], depth, depth == 3))
        assert len(levels[-1]) == ns["presses"](code, 2)
        codes.append({"code": code, "levels": levels, "by_robots": [str(ns["presses"](code, r)) for r in range(26)]})
    p1 = sum(len(c["levels"][-1]) * int(c["code"][:-1]) for c in codes)
    assert str(p1) == printed["Part 1"]
    print(name, [len(c["levels"][-1]) for c in codes])
    return {"name": name, "codes": codes, "answers": [printed["Part 1"], printed["Part 2"]]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
