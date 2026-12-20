"""Build bingo.html: run ../day04.py on the example and on the real input; it prints an Answer line each time a board
wins, so the first is part 1 and the last part 2. Inject the draws and boards with those answers;
the page plays the game itself and checks them.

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
    out = os.path.join(HERE, "bingo.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re


def dataset(name, path, want=None):
    ns, printed = solve(path)
    wins = [int(l.split(": ")[1]) for l in printed["lines"] if l.startswith("Answer: ")]
    got = [wins[0], wins[-1]]
    if want:
        assert got == want, (name, got)
    text = [l.strip() for l in open(path)]
    boards = [[list(map(int, text[i + j].split())) for j in range(5)] for i in range(2, len(text) - 4, 6)]
    print(name, got, len(boards), "boards")
    return {"name": name, "draw": list(map(int, text[0].split(","))), "boards": boards, "answers": got}


ex = dataset("example", os.path.join(DAY_DIR, "test.txt"), [4512, 1924])
inp = dataset("input", os.path.join(DAY_DIR, "input.txt"))
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day04.txt"), encoding="utf-8").read())]
assert inp["answers"] == recorded, (inp["answers"], recorded)
write({"example": ex, "input": inp})
