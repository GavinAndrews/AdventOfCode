"""Build science-for-hungry-people.html: every 100-teaspoon recipe's score, the best one, and the best at exactly 500 calories.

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
SCRIPT = os.path.join(DAY_DIR, "day15.py")


def solve(input_path):
    """Run day15.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "science-for-hungry-people.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
read_ingredients, solve, score, recipes = sol["read_ingredients"], sol["solve"], sol["score"], sol["recipes"]
import re


def names(path):
    return [line.split(":")[0] for line in open(path) if line.strip()]


def dataset(path, label):
    ings = read_ingredients(path)
    (p1, a1), (p2, a2) = solve(ings)
    n = len(ings)
    d = {"label": label, "names": names(path), "ings": ings, "answers": [p1, p2], "best": list(a1), "best500": list(a2)}
    if n == 2:
        d["curve"] = [score(ings, (a, 100 - a))[0] for a in range(101)]
        d["cal"] = [score(ings, (a, 100 - a))[1] for a in range(101)]
    else:
        grid = [[-1] * 101 for _ in range(101)]
        grid5 = [[-1] * 101 for _ in range(101)]
        for am in recipes(n, 100):
            s, c = score(ings, am)
            a, b = am[0], am[1]
            grid[a][b] = max(grid[a][b], s)
            if c == 500:
                grid5[a][b] = max(grid5[a][b], s)
        d["grid"], d["grid5"] = grid, grid5
    return d


data = {"example": dataset(os.path.join(DAY_DIR, "test.txt"), "Example: 2 ingredients"),
        "input": dataset(os.path.join(DAY_DIR, "input.txt"), "Your 4 ingredients")}
assert data["example"]["answers"] == [62842880, 57600000] and data["input"]["answers"] == [18965440, 15862900]
write(data)
