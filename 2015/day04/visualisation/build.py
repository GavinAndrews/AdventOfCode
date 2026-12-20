"""Build the-ideal-stocking-stuffer.html: the MD5 search for AdventCoins: every record run of leading zeros on the way, and how rare each
extra zero is.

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
SCRIPT = os.path.join(DAY_DIR, "day04.py")


def solve(input_path):
    """Run day04.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "the-ideal-stocking-stuffer.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day4.kt); this repeats its search in Python and checks the Kotlin tests' values.
import hashlib


def mine(key, zeros):
    """Search n = 0, 1, 2 ... for the first MD5(key + n) starting with `zeros` zeros.
    Returns that n, each new record of leading zeros [n, hash], and how many hashes had each number of leading zeros."""
    records, best, counts, n = [], -1, [0] * 8, 0
    while True:
        h = hashlib.md5(f"{key}{n}".encode()).hexdigest()
        z = len(h) - len(h.lstrip("0"))
        counts[min(z, 7)] += 1
        if z > best:
            best = z
            records.append([n, h])
        if z >= zeros:
            return n, records, counts
        n += 1


def dataset(key, zeros, label):
    n, records, counts = mine(key, zeros)
    return {"label": label, "key": key, "zeros": zeros, "answer": n, "records": records, "counts": counts}


key = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {"example": dataset("abcdef", 5, "Example: abcdef"), "example2": dataset("pqrstuv", 5, "Example: pqrstuv"),
        "input": dataset(key, 5, "Part 1: five zeros"), "input2": dataset(key, 6, "Part 2: six zeros")}
assert data["example"]["answer"] == 609043 and data["example2"]["answer"] == 1048970  # Day4Test.testExamples
assert data["input"]["answer"] == 117946 and data["input2"]["answer"] == 3938038  # Day4Test.testPart1, testPart2
write(data)
