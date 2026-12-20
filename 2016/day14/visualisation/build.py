"""Build one-time-pad.html: every index whose hash has a triple, the 64 that become keys, and the later hash with five in a row
that confirms each.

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
SCRIPT = os.path.join(DAY_DIR, "day14.py")


def solve(input_path):
    """Run day14.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "one-time-pad.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day14.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: hash salt + index (part 2 re-hashes 2016 more times); an index is a key if its hash has a
# triple and one of the next 1,000 hashes has the same character five in a row; the answer is the
# index of the 64th key. The examples and answers are Day14Test.kt's.
import hashlib
import re
from functools import lru_cache

TRIPLE, FIVE = re.compile(r"(.)\1\1"), re.compile(r"(.)\1{4}")


def run(salt, stretch):
    @lru_cache(maxsize=None)
    def h(i):
        s = hashlib.md5(f"{salt}{i}".encode()).hexdigest()
        for _ in range(2016 if stretch else 0):
            s = hashlib.md5(s.encode()).hexdigest()
        return s

    keys, triples, i = [], [], 0
    while len(keys) < 64:
        m = TRIPLE.search(h(i))
        if m:
            ch = m.group(1)
            triples.append(i)
            conf = next((j for j in range(i + 1, i + 1001) if ch * 5 in h(j)), None)
            if conf is not None:
                keys.append([i, ch, conf])
        i += 1
    return {"keys": keys, "triples": triples, "answer": keys[-1][0], "stretch": stretch}


salt = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {"example": run("abc", False), "example2": run("abc", True), "input": run(salt, False), "input2": run(salt, True)}
for k, v in data.items():
    v["salt"] = "abc" if k.startswith("example") else salt
assert [data[k]["answer"] for k in ("example", "example2", "input", "input2")] == [22728, 22551, 16106, 22423]
write(data)
