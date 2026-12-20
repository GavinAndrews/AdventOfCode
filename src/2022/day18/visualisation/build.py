"""Build lava-droplet.html: run ../day18.py on the example and on the real input and inject the lava cubes, the air cubes its
steam flood fill could not reach (the pockets), and its two printed answers. The page counts the
faces itself and draws the droplet layer by layer and in 3D.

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
SCRIPT = os.path.join(DAY_DIR, "day18.py")


def solve(input_path):
    """Run day18.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "lava-droplet.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    got = [int(x) for x in printed["lines"][-2:]]
    if name == "example":
        assert got == [64, 58], got
    lava = set(ns["lava"])
    steam = ns["steam"]
    lo, hi = min(min(c) for c in lava), max(max(c) for c in lava)
    pockets = sorted([x, y, z] for x in range(lo, hi + 1) for y in range(lo, hi + 1) for z in range(lo, hi + 1)
                     if (x, y, z) not in lava and (x, y, z) not in steam)
    print(name, len(lava), "cubes", len(pockets), "trapped", got)
    return {"name": name, "lava": sorted(list(c) for c in lava), "pockets": pockets, "answers": got}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
