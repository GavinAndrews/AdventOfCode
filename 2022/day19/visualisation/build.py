"""Build robot-factory.html for 2022 Day 19.

Loads ../day19.py and calls its read and best (a depth-first search over
which robot to build next, with a bound on the geodes still possible) on the
example and on the real input. Part 1 adds id * best over every blueprint in
24 minutes, and part 2 multiplies the best of the first three in 32 minutes.
The answers are checked against day19.txt and the example's 33 and 56 * 62.

The best plan for each blueprint is kept for the page, which replays it
minute by minute.
"""
import json
import math
import os
import re
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


NS = runpy.run_path(os.path.join(DAY_DIR, "day19.py"))
best, parse = NS["best"], NS["read"]


def dataset(path):
    bps = parse(path)
    p1 = [best(c, 24) for _, c in bps]
    p2 = [best(c, 32) for _, c in bps[:3]]
    return {"blueprints": [[i, [list(x) for x in c]] for i, c in bps], "p1": p1, "p2": p2,
            "answers": [sum(i * g for (i, _), (g, _) in zip(bps, p1)), math.prod(g for g, _ in p2)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day19.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [33, 56 * 62], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "robot-factory.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
