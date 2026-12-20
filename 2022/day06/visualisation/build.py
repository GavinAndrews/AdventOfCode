"""Build tuning-trouble.html: run ../day06.py on each worked example in day06.txt (test.txt here holds Day 5's crates, so the
examples are read from the puzzle text) and on the real input, and inject each stream with its two
printed answers. The page slides the window along the stream and checks both markers.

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
    out = os.path.join(HERE, "tuning-trouble.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re
import tempfile

text = open(os.path.join(DAY_DIR, "day06.txt"), encoding="utf-8").read()
m1 = dict(re.findall(r"^(\w+): first marker after character (\d+)$", text.split("--- Part Two ---")[0], re.M))
m2 = dict(re.findall(r"^(\w+): first marker after character (\d+)$", text.split("--- Part Two ---")[1], re.M))
m1["mjqjpqmgbljsphdztnvjfqwrcgsmlb"] = "7"  # given in the prose, not on its own line


def dataset(name, path, want=None):
    ns, printed = solve(path)
    got = [int(x) for x in printed["lines"][-2:]]
    if want:
        assert got == want, (name, got, want)
    return {"name": name, "stream": open(path).read().strip(), "answers": got}


examples = []
for s in m2:
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        f.write(s + "\n")
    examples.append(dataset(s, f.name, [int(m1[s]), int(m2[s])]))
    os.unlink(f.name)
print(len(examples), "examples checked")
inp = dataset("input", os.path.join(DAY_DIR, "input.txt"))
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", text)]
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("input", inp["answers"])
write({"examples": examples, "input": inp})
