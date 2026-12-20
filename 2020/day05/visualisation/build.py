"""Build binary-boarding.html: run ../day05.py on the real input and read 'Largest N' and 'Missing Number is N'. It reads each
boarding pass as a 10-bit binary number (B and R are 1, F and L are 0), so the seat ID is the number
itself; the missing seat is the arithmetic-series sum from the smallest to the largest ID less the
sum of the IDs. The example (test.txt, the puzzle's four passes) is decoded the same way and checked
against 357, 567, 119 and 820; it has no missing seat, so it shows part 1 only.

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
SCRIPT = os.path.join(DAY_DIR, "day05.py")


def solve(input_path):
    """Run day05.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "binary-boarding.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def decode(p):
    return int(p.replace("B", "1").replace("F", "0").replace("R", "1").replace("L", "0"), 2)


def passes(name):
    return [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]


ex = passes("test.txt")
assert [decode(p) for p in ex] == [357, 567, 119, 820]
ns, printed = solve(os.path.join(DAY_DIR, "input.txt"))
p1 = int(next(l for l in printed["lines"] if l.startswith("Largest ")).split()[-1])
p2 = int(next(l for l in printed["lines"] if l.startswith("Missing Number is ")).split()[-1])
inp = passes("input.txt")
ids = {decode(p) for p in inp}
assert p1 == max(ids) and p2 not in ids and {p2 - 1, p2 + 1} <= ids
assert [p1, p2] == [994, 741]
print("example", [decode(p) for p in ex], "input", p1, p2)
write({"example": {"passes": ex, "answers": [820, None]}, "input": {"passes": inp, "answers": [p1, p2]}})
