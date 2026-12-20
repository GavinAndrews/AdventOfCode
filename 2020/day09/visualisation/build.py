"""Build encoding-error.html: run ../day09.py on the real input (it hard-codes a 25-number window and part 2's target, so it
cannot run on the example) and read its two answers. The example (test.txt) uses a window of 5, so
it is worked here the same way: the first number that is not the sum of two of the previous window,
then the contiguous run that adds up to it, answered by its smallest plus largest. Checked against
the puzzle's 127 / 62 and day09.txt.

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
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "encoding-error.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import itertools


def weakness(nums, n):
    for k in range(n, len(nums)):
        if not any(x + y == nums[k] for x, y in itertools.combinations(nums[k - n:k], 2)):
            bad = nums[k]
            break
    for i in range(len(nums)):
        for j in range(i + 2, len(nums) + 1):
            s = sum(nums[i:j])
            if s == bad:
                return k, bad, i, j, min(nums[i:j]) + max(nums[i:j])
            if s > bad:
                break


def dataset(name, n):
    nums = [int(l) for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    k, bad, i, j, p2 = weakness(nums, n)
    return {"nums": nums, "window": n, "answers": [bad, p2]}


ex = dataset("test.txt", 5)
assert ex["answers"] == [127, 62], ex["answers"]
ns, printed = solve(os.path.join(DAY_DIR, "input.txt"))
got = [int(next(l for l in printed["lines"] if l.startswith(p)).split(": ")[1]) for p in ("Part1 Solution", "Part2 Solution")]
inp = dataset("input.txt", 25)
assert got == inp["answers"] == [373803594, 51152360], (got, inp["answers"])
print("example", ex["answers"], "input", got)
write({"example": ex, "input": inp})
