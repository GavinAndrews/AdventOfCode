"""Build n-body.html: the four moons' orbits, their energy, and the separate cycles of x, y and z whose lowest common
multiple is part 2.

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
SCRIPT = os.path.join(DAY_DIR, "day12.py")


def solve(input_path):
    """Run day12.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "n-body.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The page simulates the moons itself; this hands it the starting positions and Day12.py's
# answers (its solve(), called directly) to check against.
fns = runpy.run_path(os.path.join(DAY_DIR, "Day12.py"))


def dataset(name, steps):
    moons = [[m.px, m.py, m.pz] for m in fns["read_moons"](os.path.join(DAY_DIR, name))]
    energy, repeat, periods = fns["solve"](os.path.join(DAY_DIR, name), steps)
    return {"moons": moons, "steps": steps, "periods": list(periods), "answers": [energy, repeat]}


ex = dataset("test.txt", 10)
assert ex["answers"] == [179, 2772], ex["answers"]
ex2 = dataset("test2.txt", 100)
assert ex2["answers"] == [1940, 4686774924], ex2["answers"]
inp = dataset("input.txt", 1000)
assert inp["answers"] == [5350, 467034091553512], inp["answers"]
print("example", ex["answers"], "example2", ex2["answers"], "input", inp["answers"], inp["periods"])
write({"example": ex, "example2": ex2, "input": inp})
