"""Build rope-bridge.html: run ../day09.py on the two examples and on the real input and inject the motions with its two
printed answers. The page moves the rope itself, a step at a time, with the same rule as
adjust_tail, and checks the counts of squares the tail visits.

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
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "rope-bridge.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path, want=None):
    ns, printed = solve(path)
    got = [int(x) for x in printed["lines"][-2:]]
    if want:
        assert got == want, (name, got)
    print(name, got)
    return {"name": name, "motions": [l.strip() for l in open(path) if l.strip()], "answers": got}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt"), [13, 1]),
       "larger": dataset("larger", os.path.join(DAY_DIR, "test2.txt"), [88, 36]),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
