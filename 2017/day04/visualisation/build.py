"""Build high-entropy-passphrases.html: every passphrase, with the repeated words (part 1) or anagrams (part 2) that make it invalid.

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
    out = os.path.join(HERE, "high-entropy-passphrases.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day4.kt), and there is no Kotlin compiler here, so this build repeats its
# check in Python: a passphrase is invalid if a word repeats (part 1), or if two words are anagrams,
# that is, the same once their letters are sorted (part 2). The answers are checked against
# Day4Test.kt's expected values.


def clashes(words, part2):
    key = ["".join(sorted(w)) if part2 else w for w in words]
    return [i for i, k in enumerate(key) if key.count(k) > 1]


def dataset(name):
    lines = [l.split() for l in open(os.path.join(DAY_DIR, name)).read().splitlines() if l.strip()]
    c1 = [clashes(ws, False) for ws in lines]
    c2 = [clashes(ws, True) for ws in lines]
    return {"lines": [" ".join(ws) for ws in lines], "c1": c1, "c2": c2,
            "answers": [sum(not c for c in c1), sum(not c for c in c2)]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 2 and data["example2"]["answers"][1] == 3
assert data["input"]["answers"] == [337, 231]
write(data)
