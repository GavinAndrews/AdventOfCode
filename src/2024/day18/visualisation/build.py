"""Build falling-bytes.html: run ../day18.py on the real input and inject the falling bytes with both answers. The page runs a
breadth-first search after any number of fallen bytes itself, and checks the step count after 1024
bytes and the first byte that cuts the exit off.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part"))
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "falling-bytes.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(path):
    ns, printed = solve(path)
    print("input", len(ns["falling"]), "bytes", printed["Part 1"], printed["Part 2"])
    return {"size": ns["SIZE"], "falling": ns["falling"], "answers": [int(printed["Part 1"]), printed["Part 2"]]}


write(dataset(os.path.join(DAY_DIR, "input.txt")))
