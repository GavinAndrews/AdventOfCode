"""Build adapter-array.html: run ../day10.py on both examples (test.txt, test2.txt) and the real input and inject the sorted
adapters with its two printed answers. The page rebuilds the chain, finds the runs of 1-jolt gaps as
day10.py does, multiplies 1 + C(L-1,1) + C(L-1,2) across them and checks that against both answers
and a plain dynamic-programming count.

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
    out = os.path.join(HERE, "adapter-array.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    p1, p2 = int(printed["lines"][0]), int(printed["lines"][1])
    return {"adapters": ns["sorted_numbers"], "answers": [p1, str(p2)]}


ex = dataset("test.txt")
assert ex["answers"] == [35, "8"], ex["answers"]
ex2 = dataset("test2.txt")
assert ex2["answers"] == [220, "19208"], ex2["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [3000, "193434623148032"], inp["answers"]
print("examples", ex["answers"], ex2["answers"], "input", inp["answers"])
write({"example": ex, "example2": ex2, "input": inp})
