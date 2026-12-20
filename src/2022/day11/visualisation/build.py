"""Build monkey-business.html for 2022 Day 11.

day11.py ends with asserts that only hold for the real input, so instead of
running the whole file this loads its Monkey class (everything above the
`lines = ...` line) and plays the rounds with Monkey.turn, recording as it
goes. The recorded answers in day11.txt and the example's 10605 and
2713310158 are checked.

1. Part 1: 20 rounds; after each inspection the worry level is divided by 3.
2. Part 2: 10,000 rounds with no division. The numbers would grow without
   limit, but every monkey only asks "is it divisible by d?", and that
   answer is unchanged by reducing modulo the product of all the d's.
   Monkey.turn takes that product as `modulus`.
3. Monkey business is the product of the two largest inspection counts.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)

src = open(os.path.join(DAY_DIR, "day11.py"), encoding="utf-8").read()
ns = {}
exec(src[:src.index("\nlines = ")], ns)
Monkey = ns["Monkey"]


def play(lines, rounds, part2):
    monkeys = [Monkey(lines[i:i + 6]) for i, l in enumerate(lines) if l.startswith("Monkey ")]
    modulus = 1
    for m in monkeys:
        modulus *= m.divider
    counts, held, throws = [], [], [[0] * len(monkeys) for _ in monkeys]
    keep = set(range(0, rounds + 1, max(1, rounds // 200))) | {rounds}
    if 0 in keep:
        counts.append([0] * len(monkeys))
        held.append([list(m.items) for m in monkeys])
    for r in range(1, rounds + 1):
        for k, m in enumerate(monkeys):
            sizes = [len(x.items) for x in monkeys]
            m.turn(monkeys, modulus if part2 else None)  # steps 1 and 2
            for j, x in enumerate(monkeys):
                if j != k:
                    throws[k][j] += len(x.items) - sizes[j]
        if r in keep:
            counts.append([m.inspections for m in monkeys])
            held.append([list(m.items) for m in monkeys] if not part2 else [len(m.items) for m in monkeys])
    top = sorted((m.inspections for m in monkeys), reverse=True)
    return {"rounds": sorted(keep), "counts": counts, "held": held, "throws": throws,
            "business": top[0] * top[1]}  # step 3


def dataset(path):
    lines = [l.strip() for l in open(path)]
    monkeys = [Monkey(lines[i:i + 6]) for i, l in enumerate(lines) if l.startswith("Monkey ")]
    desc = [{"op": m.op, "arg": m.arg, "div": m.divider, "t": m.monkey_true, "f": m.monkey_false} for m in monkeys]
    p1, p2 = play(lines, 20, False), play(lines, 10000, True)
    return {"monkeys": desc, "parts": [p1, p2], "answers": [p1["business"], p2["business"]]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day11.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [10605, 2713310158], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "monkey-business.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
