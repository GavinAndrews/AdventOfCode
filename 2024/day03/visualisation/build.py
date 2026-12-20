"""Build corrupted-memory.html for 2024 Day 3.

day03.py and day03b.py print bare numbers (day03b.py prints its do/don't
position lists first), so this solves the day afresh and checks the answers
recorded in day03.txt, plus the examples' 161 and 48:

1. One regular expression finds every mul(X,Y) with 1-3 digit numbers, and
   every do() and don't(), in the order they appear.
2. Part 1 adds every product. Part 2 walks the matches with a switch that
   do() turns on and don't() turns off, adding only products made while on.

The page shows the memory with every instruction marked, and the running
totals.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
PATTERN = re.compile(r"mul\((\d{1,3}),(\d{1,3})\)|do\(\)|don't\(\)")


def dataset(path):
    text = open(path).read()
    found, on, totals = [], True, [0, 0]
    for m in PATTERN.finditer(text):  # step 1
        word = m.group(0)
        if word == "do()":
            on = True
            found.append([m.start(), m.end(), "do", 0])
        elif word == "don't()":
            on = False
            found.append([m.start(), m.end(), "dont", 0])
        else:  # step 2
            p = int(m.group(1)) * int(m.group(2))
            totals[0] += p
            totals[1] += p if on else 0
            found.append([m.start(), m.end(), "on" if on else "off", p])
    return {"text": text, "found": found, "answers": totals}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day03.txt"), encoding="utf-8").read())]
ex1, ex2 = dataset(os.path.join(DAY_DIR, "test.txt")), dataset(os.path.join(DAY_DIR, "test2.txt"))
assert ex1["answers"][0] == 161 and ex2["answers"][1] == 48, (ex1["answers"], ex2["answers"])
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("examples", ex1["answers"], ex2["answers"], "input", inp["answers"])

data = {"example": dict(ex2, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "corrupted-memory.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
