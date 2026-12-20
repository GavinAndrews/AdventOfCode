"""Build elves-look-elves-say.html: fifty rounds of look-and-say: each round's opening digits, its length, and the growth ratio closing
in on Conway's constant.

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
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "elves-look-elves-say.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
look_and_say, lengths = sol["look_and_say"], sol["lengths"]


def dataset(start, rounds, label):
    s, heads, counts = start, [start[:240]], [[start.count(d) for d in "123"]]
    for _ in range(rounds):
        s = look_and_say(s)
        heads.append(s[:240])
        counts.append([s.count(d) for d in "123"])
    return {"label": label, "start": start, "rounds": rounds, "heads": heads, "counts": counts, "lengths": lengths(start, rounds)}


start = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {"example": dataset("1", 30, "Example: from 1"), "input": dataset(start, 50, "Your start")}
assert data["example"]["heads"][5] == "312211"
assert data["input"]["lengths"][40] == 252594 and data["input"]["lengths"][50] == 3579328
assert all(sum(c) == n for c, n in zip(data["input"]["counts"], data["input"]["lengths"]))
write(data)
