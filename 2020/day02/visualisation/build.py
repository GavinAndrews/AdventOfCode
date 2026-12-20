"""Build password-philosophy.html for 2020 Day 2.

Runs ../day02.py (a ply lexer and grammar for each line) on the example and
the real input, and takes its two answers: the lines it prints that are just
a number. The lines are also read here with a regular expression and the two
policies re-checked, as a cross-check:

1. Part 1: the letter must appear in the password between lo and hi times.
2. Part 2: exactly one of positions lo and hi (1-based) holds the letter,
   the exclusive or that day02.py writes as at_first ^ at_second.

The lines and both answers are injected; the page re-checks every password.
"""
import json
import os
import re
import runpy
import shutil
import tempfile
import contextlib
import io

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def dataset(name):
    rows = [list(re.match(r"(\d+)-(\d+) (\w): (\w+)", l).groups()) for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    rows = [[int(a), int(b), c, p] for a, b, c, p in rows]
    p1 = sum(lo <= p.count(c) <= hi for lo, hi, c, p in rows)  # step 1
    p2 = sum((p[lo - 1] == c) ^ (p[hi - 1] == c) for lo, hi, c, p in rows)  # step 2
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(os.path.join(DAY_DIR, name), os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                runpy.run_path(os.path.join(DAY_DIR, "day02.py"))
        finally:
            os.chdir(old)
    printed = [int(l) for l in out.getvalue().split("\n") if l.strip().isdigit()]
    assert printed == [p1, p2], (printed, p1, p2)
    return {"rows": rows, "answers": [p1, p2]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day02.txt"), encoding="utf-8").read())]
ex = dataset("test.txt")
assert ex["answers"] == [2, 1], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps({"example": ex, "input": inp}, separators=(",", ":")))
out = os.path.join(HERE, "password-philosophy.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
