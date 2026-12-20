"""Build trebuchet.html for 2023 Day 1.

day01.py does part 2 only (the line that would cut it down to digits for part
1 is commented out), so this solves both parts afresh and checks the answers
recorded in day01.txt and the examples' 142 (test.txt) and 281 (test2.txt):

1. Scan from the left for the first place a digit starts, and from the right
   for the last; the calibration value is the two read as a two-digit number.
2. In part 2 the words one to nine count as digits too. Scanning each end
   separately keeps overlaps right: "eightwo" starts with eight and ends
   with two.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def found(line, words):  # every (position, length, digit) where a digit starts
    out = []
    for i in range(len(line)):
        if line[i].isdigit():
            out.append((i, 1, int(line[i])))
        elif words:
            out += [(i, len(w), k + 1) for k, w in enumerate(WORDS) if line.startswith(w, i)]
    return out


def value(line, words):  # step 1 (with step 2 when words is True)
    f = found(line, words)
    return 10 * f[0][2] + f[-1][2] if f else 0


def dataset(path, parts):
    lines = [l.strip() for l in open(path) if l.strip()]
    return {"lines": lines, "answers": [sum(value(l, w) for l in lines) if p else None for p, w in zip(parts, (False, True))]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day01.txt"), encoding="utf-8").read())]
ex1 = dataset(os.path.join(DAY_DIR, "test.txt"), (True, False))
ex2 = dataset(os.path.join(DAY_DIR, "test2.txt"), (False, True))
assert ex1["answers"][0] == 142 and ex2["answers"][1] == 281, (ex1, ex2)
inp = dataset(os.path.join(DAY_DIR, "input.txt"), (True, True))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("examples", ex1["answers"], ex2["answers"], "input", inp["answers"])

data = {"example": dict(ex1, name="example"), "example2": dict(ex2, name="example2"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "trebuchet.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
