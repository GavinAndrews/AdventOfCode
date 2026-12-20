"""Build robot-tree.html: run ../day14.py on the real input and inject the robots, day14.py's two best offsets (tx, ty) and
both answers. The page moves the robots itself, works out the x and y variance for every second and
checks the safety factor and the tree time.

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
SCRIPT = os.path.join(DAY_DIR, "day14.py")


def solve(input_path):
    """Run day14.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "robot-tree.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(path):
    ns, printed = solve(path)
    print("input", len(ns["robots"]), "robots, tx", ns["tx"], "ty", ns["ty"], printed["Part 1"], printed["Part 2"])
    return {"robots": [list(r) for r in ns["robots"]], "W": ns["W"], "H": ns["H"], "tx": ns["tx"], "ty": ns["ty"],
            "answers": [int(printed["Part 1"]), int(printed["Part 2"])]}


write(dataset(os.path.join(DAY_DIR, "input.txt")))
