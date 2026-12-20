"""Build coprocessor-conflagration.html: the program with how often each line runs, and the 1,001 numbers part 2 tests, prime or composite.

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
SCRIPT = os.path.join(DAY_DIR, "day23.py")


def solve(input_path):
    """Run day23.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "coprocessor-conflagration.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day23.py's read_program(), run() (with its per-line counts), candidates() and part2().
# Input only: the puzzle has no example program, so this page stays off the site.
import sympy

fns = runpy.run_path(SCRIPT)
program = fns["read_program"](os.path.join(DAY_DIR, "input.txt"))
counts = [0] * len(program)
reg, muls = fns["run"](program, 0, counts=counts)
r1, _ = fns["run"](program, 1, stop_at=program.index(["set", "f", "1"]))
nums = fns["candidates"](program)
data = {"input": {"program": [" ".join(p) for p in program], "counts": counts, "muls": muls, "b1": reg["b"],
                  "range": [nums.start, nums.stop - 1, nums.step], "prime": "".join("1" if sympy.isprime(n) else "0" for n in nums),
                  "muls2": sum((n - 2) ** 2 for n in nums), "answers": [muls, fns["part2"](program)]}}
assert data["input"]["answers"] == [6241, 909] and muls == (reg["b"] - 2) ** 2
print(data["input"]["range"], data["input"]["muls2"], sum(counts))
write(data)
