"""Build toboggan-trajectory.html: run ../day03.py on the example (test.txt) and the real input; it prints the tree count for each of
the five slopes (part 1 is right 3, down 1) and their product. The page walks each slope over the
repeating map itself and checks every count.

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
SCRIPT = os.path.join(DAY_DIR, "day03.py")


def solve(input_path):
    """Run day03.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "toboggan-trajectory.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    counts = {}
    for l in printed["lines"]:
        if "Tree Count:" in l:
            a, b, *_ = l.split()
            counts[f"{a},{b}"] = int(l.split()[-1])
    product = int(next(l for l in printed["lines"] if l.startswith("Product: ")).split()[-1])
    return {"rows": ns["rows"], "counts": counts, "answers": [counts["3,1"], product]}


ex = dataset("test.txt")
assert ex["answers"] == [7, 336], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [262, 2698900776], inp["answers"]
print("example", ex["counts"], "input", inp["counts"], inp["answers"])
write({"example": ex, "input": inp})
