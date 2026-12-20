"""Build signals-and-noise.html: the letters in each column of the repeated message, counted as the messages arrive, with the most
and least common picked out.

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
SCRIPT = os.path.join(DAY_DIR, "day06.py")


def solve(input_path):
    """Run day06.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "signals-and-noise.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day6.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: count the letters in each column of the messages; part 1 takes the most common letter of
# each column, part 2 the least common. The page counts the messages itself, so the data is just the
# messages and the answers to check against.
from collections import Counter


def solve(msgs):
    cols = [Counter(c) for c in zip(*msgs)]
    return ["".join(c.most_common()[0][0] for c in cols), "".join(min(c, key=c.get) for c in cols)]


def dataset(name, label):
    msgs = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    return {"label": label, "messages": msgs, "answers": solve(msgs)}


data = {"example": dataset("test.txt", "Example"), "input": dataset("input.txt", "Your input")}
assert data["example"]["answers"] == ["easter", "advent"] and data["input"]["answers"] == ["tzstqsua", "myregdnr"]
write(data)
