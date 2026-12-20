"""Build dive.html: run ../day02.py on the example and on the real input and inject the commands with its two printed
answers. The page steers the submarine both ways and checks them.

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
SCRIPT = os.path.join(DAY_DIR, "day02.py")


def solve(input_path):
    """Run day02.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "dive.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re


def dataset(name, path, want=None):
    ns, printed = solve(path)
    got = [int(re.search(r"Answer (\d+)", l).group(1)) for l in printed["lines"] if "Answer" in l]
    if want:
        assert got == want, (name, got)
    print(name, got)
    return {"name": name, "commands": [[a, int(b)] for a, b in (l.split() for l in open(path) if l.strip())], "answers": got}


ex = dataset("example", os.path.join(DAY_DIR, "test.txt"), [150, 900])
inp = dataset("input", os.path.join(DAY_DIR, "input.txt"))
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day02.txt"), encoding="utf-8").read())]
assert inp["answers"] == recorded, (inp["answers"], recorded)
write({"example": ex, "input": inp})
