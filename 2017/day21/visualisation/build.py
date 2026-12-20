"""Build fractal-art.html: the art grid after every enhancement, split into its 2 x 2 or 3 x 3 squares, and the pixels on at
each step.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "fractal-art.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day21.py's read_rules(), enhance(), START and pixels_on(); enhance() is applied step by step
# from START so every grid can be shown.
import numpy as np

fns = runpy.run_path(SCRIPT)
MAXW = 162


def dataset(name, iterations):
    rules = fns["read_rules"](os.path.join(DAY_DIR, name))
    g, grids = fns["START"], []
    for i in range(iterations + 1):
        if i:
            g = fns["enhance"](g, rules)
        n = len(g)
        if n <= MAXW:
            bits = np.packbits(g.flatten())
            grids.append({"n": n, "on": int(g.sum()), "hex": bits.tobytes().hex()})
        else:
            b = -(-n // MAXW)
            m = -(-n // b)
            pad = np.zeros((m * b, m * b), dtype=bool)
            pad[:n, :n] = g
            dens = pad.reshape(m, b, m, b).sum(axis=(1, 3)) / (b * b)
            grids.append({"n": n, "on": int(g.sum()), "bin": b, "m": m, "dens": "".join(str(min(9, round(9 * v))) for v in dens.flatten())})
    return {"rules": len(rules) // 8, "grids": grids}


data = {"example": dataset("test.txt", 2), "input": dataset("input.txt", 18)}
inp = fns["read_rules"](os.path.join(DAY_DIR, "input.txt"))
data["example"]["answers"] = [fns["pixels_on"](fns["read_rules"](os.path.join(DAY_DIR, "test.txt")), 2)]
data["input"]["answers"] = [fns["pixels_on"](inp, 5), fns["pixels_on"](inp, 18)]
assert data["example"]["answers"] == [12] and data["input"]["answers"] == [173, 2456178]
assert data["input"]["grids"][5]["on"] == 173 and data["input"]["grids"][18]["on"] == 2456178
print([gg["n"] for gg in data["input"]["grids"]])
write(data)
