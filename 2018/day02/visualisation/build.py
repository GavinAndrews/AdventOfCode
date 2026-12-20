"""Build inventory-management-system.html: the box IDs with a letter twice or three times, and the one pair of IDs a single letter apart.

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
    out = os.path.join(HERE, "inventory-management-system.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day02.py's read_ids(), part1() and part2(), and counts how many positions every pair of
# IDs differs in (a histogram), finding the pair part2() matched.
import itertools
from collections import Counter

fns = runpy.run_path(SCRIPT)


def dataset(name):
    ids = fns["read_ids"](os.path.join(DAY_DIR, name))
    diff = Counter()
    pair = None
    for (i, a), (j, b) in itertools.combinations(enumerate(ids), 2):
        d = sum(x != y for x, y in zip(a, b))
        diff[d] += 1
        if d == 1 and pair is None:
            pair = [i, j]
    return {"ids": ids, "diff": [diff[d] for d in range(max(diff) + 1)], "pair": pair, "answers": [fns["part1"](ids), fns["part2"](ids)]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 12 and data["example2"]["answers"][1] == "fgij"
assert data["input"]["answers"] == [5976, "xretqmmonskvzupalfiwhcfdb"]
write(data)
