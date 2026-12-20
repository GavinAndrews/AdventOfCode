"""Build ticket-fields.html for 2020 Day 16.

day16.py finds the field order with z3, which does not import in this .venv,
so this solves the day afresh and checks the answers recorded in day16.txt,
the first example's 71 (test.txt) and the second example's field order
row, class, seat (test2.txt):

1. A value is invalid if it fits no rule's two ranges. Part 1 adds up the
   invalid values on the nearby tickets; a ticket with any is thrown away.
2. Part 2: a rule can be the field at position i only if every remaining
   ticket's value at i fits it. That gives a table of possible (rule,
   position) pairs.
3. Elimination: a position (or a rule) with one possibility left is fixed,
   and taken out of every other row and column. In these puzzles that alone
   settles every field; z3 in day16.py does the same search as constraints
   (all positions distinct, each position's values must fit its rule).
4. Multiply your ticket's values in the fields starting with "departure".
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def parse(path):
    rules, mine, near = {}, None, []
    blocks = open(path).read().strip().split("\n\n")
    for line in blocks[0].splitlines():
        name, rest = line.split(": ")
        rules[name] = [list(map(int, r.split("-"))) for r in rest.split(" or ")]
    mine = list(map(int, blocks[1].splitlines()[1].split(",")))
    near = [list(map(int, l.split(","))) for l in blocks[2].splitlines()[1:]]
    return rules, mine, near


def fits(v, rule):
    return any(lo <= v <= hi for lo, hi in rule)


def dataset(name):
    rules, mine, near = parse(os.path.join(DAY_DIR, name))
    bad = [v for t in near for v in t if not any(fits(v, r) for r in rules.values())]  # step 1
    valid = [t for t in near if all(any(fits(v, r) for r in rules.values()) for v in t)]
    names = list(rules)
    possible = {n: {i for i in range(len(mine)) if all(fits(t[i], rules[n]) for t in valid)} for n in names}  # step 2
    left, order, rounds = {n: set(s) for n, s in possible.items()}, {}, 0
    while len(order) < len(names):  # step 3
        rounds += 1
        fixed = {n: next(iter(s)) for n, s in left.items() if n not in order and len(s) == 1}
        assert fixed, "elimination is stuck"
        order.update(fixed)
        for n in left:
            if n not in order:
                left[n] -= set(fixed.values())
    part2 = 1
    for n, i in order.items():
        if n.startswith("departure"):
            part2 *= mine[i]  # step 4
    return {"rules": rules, "mine": mine, "near": near, "order": order, "rounds": rounds, "answers": [sum(bad), part2]}


ex = dataset("test.txt")
assert ex["answers"][0] == 71, ex["answers"]
ex2 = dataset("test2.txt")
assert [n for n, i in sorted(ex2["order"].items(), key=lambda kv: kv[1])] == ["row", "class", "seat"], ex2["order"]
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day16.txt"), encoding="utf-8").read())]
inp = dataset("input.txt")
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "example2", ex2["order"], "input", inp["answers"], inp["rounds"], "rounds")
data = {"example": ex, "example2": ex2, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "ticket-fields.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
