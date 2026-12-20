"""Build how-about-a-nice-game-of-chess.html: every hash that starts with five zeros, and the password filling in from them, in order and by
position.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "how-about-a-nice-game-of-chess.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day5.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: MD5 the door ID followed by 0, 1, 2, ...; a hash starting with five zeros is interesting.
# Part 1 takes the 6th hex digit of the first eight interesting hashes. Part 2 reads the 6th digit
# as a position (0-7, first come first served) and the 7th as the character to put there. For the
# page it keeps every interesting hash up to the one that completes part 2.
import hashlib


def search(door):
    hits, p1, p2, i = [], "", [None] * 8, 0
    while None in p2:
        h = hashlib.md5(f"{door}{i}".encode()).hexdigest()
        if h.startswith("00000"):
            hits.append([i, h[5], h[6]])
            if len(p1) < 8:
                p1 += h[5]
            if h[5] in "01234567" and p2[int(h[5])] is None:
                p2[int(h[5])] = h[6]
        i += 1
    return {"door": door, "hits": hits, "answers": [p1, "".join(p2)], "searched": i}


door = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {"example": search("abc"), "input": search(door)}
assert data["example"]["answers"] == ["18f47a30", "05ace8e3"] and data["input"]["answers"] == ["f97c354d", "863dde27"]
write(data)
