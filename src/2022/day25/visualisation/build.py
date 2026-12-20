"""Build snafu.html: load ../day25.py and use its snafu2number and number2snafu on the example and on the real input (its
part_1 only runs as __main__), checking the answer recorded in day25.txt. The page reads the numbers
digit by digit, adds them and converts the total back to SNAFU itself, with BigInt.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "snafu.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re


def dataset(name, path):
    ns, _ = solve(path)
    nums = [l.strip() for l in open(path) if l.strip()]
    total = sum(ns["snafu2number"](s) for s in nums)
    answer = ns["number2snafu"](total)
    if name == "example":
        assert (total, answer) == (4890, "2=-1=0"), (total, answer)
    else:
        recorded = re.findall(r"Your puzzle answer was ([-=0-9]+)\.", open(os.path.join(DAY_DIR, "day25.txt"), encoding="utf-8").read())
        assert answer == recorded[0], (answer, recorded)
    print(name, total, answer)
    return {"name": name, "nums": nums, "total": str(total), "answer": answer}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
