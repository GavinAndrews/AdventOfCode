"""Build print-queue.html: run ../day05.py on the example and on the real input and inject the rules, the updates and both
answers. The page sorts each update with the rules itself and checks both sums.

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
SCRIPT = os.path.join(DAY_DIR, "day05.py")


def solve(input_path):
    """Run day05.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "print-queue.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    if name == "example":
        assert [printed["Part 1"], printed["Part 2"]] == ["143", "123"]
    print(name, len(ns["before"]), "rules", len(ns["updates"]), "updates", printed["Part 1"], printed["Part 2"])
    return {"name": name, "rules": sorted(ns["before"]), "updates": ns["updates"],
            "answers": [int(printed["Part 1"]), int(printed["Part 2"])]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
