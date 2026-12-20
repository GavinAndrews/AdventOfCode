"""Build chronal-charge.html: the 300 x 300 power grid and the best square of every size, from the prefix-sum table.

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
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "chronal-charge.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day11.py's power_grid(), prefix_sums() and best_square() for every size; checks solve().
fns = runpy.run_path(SCRIPT)


def dataset(serial):
    g = fns["power_grid"](serial)
    p = fns["prefix_sums"](g)
    best = [[int(v) for v in fns["best_square"](p, k)] for k in range(1, 301)]
    p1, p2 = fns["solve"](serial)
    assert p1 == f"{best[2][1]},{best[2][2]}"
    k = max(range(300), key=lambda i: best[i][0])
    assert p2 == f"{best[k][1]},{best[k][2]},{k + 1}"
    # each cell's power (-5..4) as one character, row by row
    return {"serial": serial, "grid": "".join(chr(ord("a") + int(v) + 5) for v in g.flatten()), "best": best, "answers": [p1, p2]}


serial = int(open(os.path.join(DAY_DIR, "input.txt")).read().strip())
data = {"example": dataset(18), "example2": dataset(42), "input": dataset(serial)}
assert data["example"]["answers"] == ["33,45", "90,269,16"] and data["input"]["answers"] == ["21,93", "231,108,14"]
print({k: v["answers"] for k, v in data.items()})
write(data)
