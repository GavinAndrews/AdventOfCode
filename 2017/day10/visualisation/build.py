"""Build knot-hash.html: the knot hash's reversals one by one, and the 64 rounds of part 2 boiling down to a dense hash.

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
    out = os.path.join(HERE, "knot-hash.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day10.kt), and there is no Kotlin compiler here, so this build repeats its
# HashString logic in Python: reverse a section of the circular list, move on by length + skip, skip
# grows by one; part 2 uses the text's character codes plus 17, 31, 73, 47, 23 over 64 rounds, then
# XORs each block of 16. The answers are checked against Day10Test.kt's expected values.
from functools import reduce

SUFFIX = [17, 31, 73, 47, 23]


def knot(lengths, n, rounds=1, trace=None):
    nums, pos, skip = list(range(n)), 0, 0
    for r in range(rounds):
        for length in lengths:
            idx = [(pos + i) % n for i in range(length)]
            vals = [nums[i] for i in idx][::-1]
            for i, v in zip(idx, vals):
                nums[i] = v
            if trace:
                trace("op", r, nums, pos, length, skip)
            pos += length + skip
            skip += 1
        if trace:
            trace("round", r, nums, pos, None, skip)
    return nums


def dense(nums):
    return "".join(f"{reduce(lambda a, b: a ^ b, nums[i:i + 16]):02x}" for i in range(0, 256, 16))


def part1(text, n):
    nums = knot([int(x) for x in text.split(",")], n)
    return nums[0] * nums[1]


def part2(text):
    return dense(knot([ord(c) for c in text] + SUFFIX, 256, 64))


def dataset(p1_text, n, p2_text):
    ops = []
    lengths = [int(x) for x in p1_text.split(",")]
    knot(lengths, n, trace=lambda kind, r, nums, pos, length, skip: ops.append({"list": nums[:], "pos": pos % n, "len": length, "skip": skip}) if kind == "op" else None)
    rounds = []
    knot([ord(c) for c in p2_text] + SUFFIX, 256, 64, trace=lambda kind, r, nums, pos, length, skip: rounds.append(nums[:]) if kind == "round" else None)
    return {"n": n, "lengths": lengths, "ops": ops, "text": p2_text, "rounds": rounds, "answers": [part1(p1_text, n), part2(p2_text)]}


test = open(os.path.join(DAY_DIR, "test.txt")).read().strip()
inp = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {"example": dataset(test, 5, ""), "input": dataset(inp, 256, inp)}
data["example"]["hashes"] = [[s, part2(s)] for s in ["", "AoC 2017", "1,2,3", "1,2,4"]]
assert data["example"]["answers"][0] == 12 and [h for _, h in data["example"]["hashes"]] == [
    "a2582a3a0e66e6e86e3812dcb672a272", "33efeb34ea91902bb2f59c9920caa6cd", "3efbe78a8d82f29979031a4aa0b16a9d", "63960835bcdc130f0b66d7ff4f6a5a8e"]
assert data["input"]["answers"] == [19591, "62e2204d2ca4f4924f6e7a80f1288786"]
write(data)
