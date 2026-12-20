"""Build knights-of-the-dinner-table.html: the round table's best seating, every pair's happiness, and how the scores of all the orders spread.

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
SCRIPT = os.path.join(DAY_DIR, "day13.py")


def solve(input_path):
    """Run day13.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "knights-of-the-dinner-table.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import itertools

sol = runpy.run_path(SCRIPT)
read_happiness, best, table_score = sol["read_happiness"], sol["best"], sol["table_score"]


def dataset(path, me, label):
    h = read_happiness(path)
    people = sorted({a for a, _ in h}) + (["me"] if me else [])
    score, table = best(h, people)
    first, *rest = people
    scores = [table_score(h, (first, *o)) for o in itertools.permutations(rest)]
    return {"label": label, "people": people, "h": [[h[a, b] for b in people] for a in people], "score": score,
            "table": [people.index(p) for p in table], "scores": sorted(scores)}


ex = os.path.join(DAY_DIR, "test.txt")
inp = os.path.join(DAY_DIR, "input.txt")
data = {"example": dataset(ex, False, "Example"), "input": dataset(inp, False, "Part 1"), "input2": dataset(inp, True, "Part 2: with you")}
assert data["example"]["score"] == 330 and data["input"]["score"] == 618 and data["input2"]["score"] == 601
write(data)
