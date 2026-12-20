"""Build lagoon.html: run ../day18.py on the example and on the real input and inject both dig plans (as day18.py reads
them: the direction and length, and the steps hidden in the colour) with its two printed answers.
The page walks each outline, adds up the shoelace sum and the border itself, and checks both areas.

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
    out = os.path.join(HERE, "lagoon.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    got = [int(x) for x in printed["lines"][-2:]]
    if name == "example":
        assert got == [62, 952408144115], got
    assert got == [ns["dig"](ns["wrong"]), ns["dig"](ns["color"])]
    print(name, len(ns["wrong"]), "steps", got)
    return {"name": name, "plans": [[list(s) for s in ns["wrong"]], [list(s) for s in ns["color"]]], "answers": [str(g) for g in got]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
