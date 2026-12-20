"""Build passport-processing.html: run ../day04.py on the puzzle's first example (test.txt), its four invalid and four valid passports
(test3.txt, test2.txt) and the real input; it prints the part 1 and part 2 counts. The page re-
checks every passport field by field with the same rules (required fields, cid optional; then the
year ranges, height in cm or in, colour patterns and the nine-digit pid) and asserts both counts.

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
    out = os.path.join(HERE, "passport-processing.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    p1, p2 = int(printed["lines"][-2]), int(printed["lines"][-1])
    passports = [dict(f.split(":", 1) for f in block.split()) for block in open(os.path.join(DAY_DIR, name)).read().strip().split("\n\n")]
    return {"passports": passports, "answers": [p1, p2]}


ex = dataset("test.txt")
assert ex["answers"][0] == 2, ex["answers"]
bad = dataset("test3.txt")
assert bad["answers"] == [4, 0], bad["answers"]
good = dataset("test2.txt")
assert good["answers"] == [4, 4], good["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [226, 160], inp["answers"]
print("examples", ex["answers"], bad["answers"], good["answers"], "input", inp["answers"])
write({"example": ex, "invalid": bad, "valid": good, "input": inp})
