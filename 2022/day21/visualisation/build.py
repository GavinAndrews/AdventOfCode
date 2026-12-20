"""Build monkey-math.html for 2022 Day 21.

day21.py, day21b.py and day21c.py lean on z3, which does not import in this
.venv, so this solves the day afresh and checks the answers recorded in
day21.txt and the example's 152 and 301:

1. The monkeys form a tree of sums: evaluate it from the leaves up (exactly,
   with Python's whole numbers; every division in the input comes out even).
2. In part 2, humn is a leaf on exactly one path down from root. Every other
   branch is a fixed number, so start at root with "both sides must be equal"
   and walk down the path undoing each operation in turn: if a + b must be
   T and b is known, a must be T - b; if a / b must be T, a is T * b; if
   b / a must be T, a is b / T; and so on. What reaches humn is the answer.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def parse(path):
    m = {}
    for line in open(path):
        if line.strip():
            name, job = line.strip().split(": ")
            m[name] = int(job) if job.isdigit() else job.split()
    return m


def value(m, n, memo):  # step 1
    if n not in memo:
        j = m[n]
        if isinstance(j, int):
            memo[n] = j
        else:
            a, op, b = value(m, j[0], memo), j[1], value(m, j[2], memo)
            if op == "/":
                assert a % b == 0
            memo[n] = {"+": a + b, "-": a - b, "*": a * b, "/": a // b}[op]
    return memo[n]


def has_humn(m, n):
    return n == "humn" or (not isinstance(m[n], int) and (has_humn(m, m[n][0]) or has_humn(m, m[n][2])))


def solve_humn(m):  # step 2
    memo = {}
    n, target, steps = "root", None, []
    while n != "humn":
        a, op, b = m[n]
        left = has_humn(m, a)
        known = value(m, b if left else a, memo)
        if n == "root":
            target = known
        elif op == "+":
            target = target - known
        elif op == "*":
            assert target % known == 0
            target = target // known
        elif op == "-":
            target = target + known if left else known - target
        elif op == "/":
            if left:
                target = target * known
            else:
                assert known % target == 0
                target = known // target
        steps.append([n, a if left else b, str(target)])
        n = a if left else b
    return target, steps


def dataset(path):
    m = parse(path)
    p1 = value(m, "root", {})
    p2, steps = solve_humn(m)
    check = dict(m)
    check["humn"] = p2
    memo = {}
    a, _, b = m["root"]
    assert value(check, a, memo) == value(check, b, memo)
    lines = [l.strip() for l in open(path) if l.strip()]
    return {"lines": lines, "steps": steps, "answers": [str(p1), str(p2)]}


recorded = re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day21.txt"), encoding="utf-8").read())
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == ["152", "301"], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], len(inp["steps"]), "steps down to humn")

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "monkey-math.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
