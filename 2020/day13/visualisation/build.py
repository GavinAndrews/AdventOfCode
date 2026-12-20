"""Build shuttle-search.html for 2020 Day 13.

Loads ../day13.py and calls its read, part1 and part2 on the example
(test.txt) and on the real input. For the page it replays part 2's
one-bus-at-a-time Chinese remainder construction, recording for each bus the
multiplier k found from the modular inverse, the earliest time r that suits
every bus so far and the period M (the product of their IDs). The arrival,
the buses, the first departure and both answers are injected too.

Run from anywhere:  python build.py
"""
import json
import os
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
NS = runpy.run_path(os.path.join(DAY_DIR, "day13.py"))


def dataset(name):
    arrive, buses = NS["read"](os.path.join(DAY_DIR, name))
    p1, p2 = NS["part1"](arrive, buses), NS["part2"](buses)
    best = min(buses, key=lambda ib: -arrive % ib[1])[1]
    r, m, steps = 0, 1, []
    for i, b in buses:
        k = (-i - r) * pow(m, -1, b) % b
        r, m = r + m * k, m * b
        steps.append({"bus": b, "index": i, "k": k, "offset": str(r), "repeat": str(m)})
    assert r == p2
    return {"target": arrive, "buses": [[i, b] for i, b in buses], "best": [best, arrive + (-arrive % best)], "steps": steps, "answers": [p1, str(p2)]}


ex = dataset("test.txt")
assert ex["answers"] == [295, "1068781"], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [136, "305068317272992"], inp["answers"]
print("example", ex["answers"], "input", inp["answers"], [s["k"] for s in inp["steps"]])
data = {"example": ex, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "shuttle-search.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
