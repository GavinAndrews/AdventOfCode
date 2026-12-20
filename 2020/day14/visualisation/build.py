"""Build docking-data.html for 2020 Day 14.

Runs ../day14.py on the real input (it prints part 1 and part 2 as bare
numbers) and checks them against day14.txt. day14.py runs both parts on any
file, and part 2 on the first example would float 34 bits (2^34 addresses),
so the examples are worked here instead, the same way, and checked against
the puzzle's 165 (test.txt, part 1) and 208 (test2.txt, part 2):

1. Part 1: a mask's 1s and 0s overwrite those bits of the value; X leaves
   the value's bit alone. day14.py turns the mask into an AND mask (1 where
   X or 1) and an OR mask (1 where 1).
2. Part 2: the mask applies to the address instead. 1 sets the bit, 0 leaves
   it, and X "floats": the value is written to every address you get by
   setting those bits to each combination of 0 and 1, 2^(number of X)
   addresses in all.
3. Each answer is the sum of everything left in memory.
"""
import contextlib
import io
import json
import os
import re
import runpy
import shutil
import tempfile
import warnings

warnings.filterwarnings("ignore", category=SyntaxWarning)  # day14.py has "mem\[" in plain strings

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def run_day14(path):
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                runpy.run_path(os.path.join(DAY_DIR, "day14.py"))
        finally:
            os.chdir(old)
    return [int(x) for x in out.getvalue().split()[:2]]


def part1(lines):
    mem, mask = {}, None
    for line in lines:
        if line.startswith("mask"):
            mask = line[7:]
        else:
            a, v = map(int, re.match(r"mem\[(\d+)] = (\d+)", line).groups())
            andm, orm = int(mask.replace("X", "1"), 2), int(mask.replace("X", "0"), 2)  # step 1
            mem[a] = v & andm | orm
    return sum(mem.values())


def part2(lines):
    mem, mask = {}, None
    for line in lines:
        if line.startswith("mask"):
            mask = line[7:]
        else:
            a, v = map(int, re.match(r"mem\[(\d+)] = (\d+)", line).groups())
            xs = [35 - i for i, ch in enumerate(mask) if ch == "X"]  # step 2
            base = (a | int(mask.replace("X", "0"), 2)) & ~sum(1 << b for b in xs)
            for k in range(1 << len(xs)):
                mem[base | sum(1 << b for j, b in enumerate(xs) if k >> j & 1)] = v
    return sum(mem.values())


def lines_of(name):
    return [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]


ex1, ex2, inp = lines_of("test.txt"), lines_of("test2.txt"), lines_of("input.txt")
assert part1(ex1) == 165 and part2(ex2) == 208
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day14.txt"), encoding="utf-8").read())]
got = run_day14(os.path.join(DAY_DIR, "input.txt"))
assert got == recorded == [part1(inp), part2(inp)], (got, recorded)
print("example 1:", part1(ex1), "example 2:", part2(ex2), "input:", got)
data = {"example": {"lines": ex1, "answers": [str(part1(ex1)), None]},
        "example2": {"lines": ex2, "answers": [str(part1(ex2)), str(part2(ex2))]},
        "input": {"lines": inp, "answers": [str(got[0]), str(got[1])]}}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "docking-data.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
