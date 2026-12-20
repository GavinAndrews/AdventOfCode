"""Build locks-and-keys.html: run ../day25.py on the example and on the real input and inject every lock's and key's pin heights
(from day25.py's convert_to_heights). The page tests every lock against every key itself and checks
the count against day25.py's answer.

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
SCRIPT = os.path.join(DAY_DIR, "day25.py")


def solve(input_path):
    """Run day25.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "locks-and-keys.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re


def dataset(name, path):
    ns, printed = solve(path)
    locks = [ns["convert_to_heights"](l) for l in ns["locks"]]
    keys = [ns["convert_to_heights"](k) for k in ns["keys"]]
    answer = int(re.findall(r"\d+", printed["lines"][-1])[-1])
    assert answer == ns["valid_pairs"]
    print(name, len(locks), "locks", len(keys), "keys", answer, "fit")
    return {"name": name, "locks": locks, "keys": keys, "answer": answer}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
