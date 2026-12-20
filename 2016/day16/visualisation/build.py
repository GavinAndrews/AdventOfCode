"""Build dragon-checksum.html: the data doubling by the dragon curve until it fills the disk, then the checksum halving it down to
an odd length.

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
SCRIPT = os.path.join(DAY_DIR, "day16.py")


def solve(input_path):
    """Run day16.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "dragon-checksum.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day16.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: grow the data as a + "0" + reverse(not a) until it is long enough, cut it to the disk size,
# then replace each pair with 1 if the two bits match (else 0) until the length is odd. The answers are
# checked against Day16Test.kt's expected values; the example is the puzzle's (10000 on a 20-bit disk).


def fill(a, size, stages=None):
    while len(a) < size:
        a = a + "0" + "".join("1" if ch == "0" else "0" for ch in reversed(a))
        if stages is not None:
            stages.append(len(a))
    return a[:size]


def checksum(d, levels=None):
    while len(d) % 2 == 0:
        d = "".join("1" if d[i] == d[i + 1] else "0" for i in range(0, len(d), 2))
        if levels is not None:
            levels.append(d)
    return d


def dataset(seed, size, label, keep=True):
    stages, levels = [len(seed)], []
    d = fill(seed, size, stages)
    c = checksum(d, levels)
    return {"label": label, "seed": seed, "size": size, "stages": stages,
            "data": d if keep else None, "levels": levels if keep else [len(l) for l in levels], "answer": c}


ex = open(os.path.join(DAY_DIR, "test.txt")).read().strip()
inp = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {"example": dataset(ex, 20, "Example: a 20-bit disk"), "input": dataset(inp, 272, "Part 1: a 272-bit disk"),
        "input2": dataset(inp, 35651584, "Part 2: a 35,651,584-bit disk", keep=False)}
assert data["example"]["answer"] == "01100"
assert data["input"]["answer"] == "10010110010011110" and data["input2"]["answer"] == "01101011101100011"
write(data)
