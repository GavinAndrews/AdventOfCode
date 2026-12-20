"""Build allergens.html: run ../day21.py on the example and on the real input and inject the foods with its two printed
answers. The page intersects each allergen's foods itself, then repeats the elimination (an allergen
down to one candidate fixes that ingredient, which comes out of every other allergen's candidates)
round by round, and checks both answers.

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
SCRIPT = os.path.join(DAY_DIR, "day21.py")


def solve(input_path):
    """Run day21.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "allergens.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    p1 = next(l for l in printed["lines"] if l.startswith("Solution to Part 1 is ")).split(" is ")[1]
    p2 = next(l for l in printed["lines"] if l.startswith("Solution for Part2 is ")).split(" is ")[1]
    foods = []
    for line in open(os.path.join(DAY_DIR, name)):
        if line.strip():
            ingred, allerg = line.strip().split(" (contains ")
            foods.append([ingred.split(), allerg[:-1].split(", ")])
    return {"foods": foods, "answers": [int(p1), p2]}


ex = dataset("test.txt")
assert ex["answers"] == [5, "mxmxvkd,sqjhc,fvjkl"], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [1930, "spcqmzfg,rpf,dzqlq,pflk,bltrbvz,xbdh,spql,bltzkxx"], inp["answers"]
print("example", ex["answers"], "input", inp["answers"])
write({"example": ex, "input": inp})
