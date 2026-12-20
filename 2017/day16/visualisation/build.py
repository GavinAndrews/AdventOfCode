"""Build permutation-promenade.html: every order the programs pass through, dance by dance, until the starting order comes back.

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
    out = os.path.join(HERE, "permutation-promenade.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day16.py's read_moves(), dance(), orders() and part2().
from collections import Counter

fns = runpy.run_path(SCRIPT)


def dataset(name, start, dances):
    moves = fns["read_moves"](os.path.join(DAY_DIR, name))
    seen = fns["orders"](moves, start)
    return {"orders": seen, "dances": dances, "moves": len(moves), "kinds": dict(Counter(m[0] for m in moves)),
            "answers": [fns["dance"](start, moves), fns["part2"](moves, start, dances)]}


data = {"example": dataset("test.txt", "abcde", 2), "input": dataset("input.txt", fns["START"], 1_000_000_000)}
assert data["example"]["answers"] == ["baedc", "ceadb"] and data["input"]["answers"] == ["kgdchlfniambejop", "fjpmholcibdgeakn"]
write(data)
