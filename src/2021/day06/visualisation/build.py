"""Build lanternfish.html for 2021 Day 6.

day06.py has `part = 2` fixed, so this runs the same idea for both parts and
checks the answers recorded in day06.txt and the example's 5934 and
26984457539:

1. Fish with the same timer behave alike, so keep nine counts, one per timer
   value 0..8, not a list of fish.
2. Each day every count moves down one; the fish at 0 return to 6 and each
   adds a new fish at 8.
3. Part 1 totals after 80 days, part 2 after 256.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
DAY, OUT, EXAMPLE = "06", "lanternfish.html", ["5934", "26984457539"]


def dataset(path):
    fish = [int(x) for x in open(path).read().split(",")]
    pop = [fish.count(t) for t in range(9)]  # step 1
    days = [pop]
    for _ in range(256):  # step 2
        pop = pop[1:7] + [pop[7] + pop[0], pop[8], pop[0]]
        days.append(pop)
    return {"fish": fish, "days": [[str(n) for n in d] for d in days],
            "answers": [str(sum(days[80])), str(sum(days[256]))]}  # step 3


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, f"day{DAY}.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == EXAMPLE, ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert [int(a) for a in inp["answers"]] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, OUT)
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
