"""Build bridge-repair.html for 2024 Day 7.

day07.py (part 1, which reads test.txt) and day07b.py (part 2) try every
operator combination and print "total=..., good=...", so this solves the day
afresh instead, and checks the totals against the answers recorded in
day07.txt:

1. Work backwards from the test value: the last operator must undo the last
   number. If the target ends in the digits of that number it may have been
   concatenated (||); if the number divides it, it may have been a product;
   and it may always have been a sum (if the target is big enough). This
   prunes almost every branch, so no combinations need listing.
2. For each equation, record one working set of operators (or none) and how
   many branches the backward search visited.

The page lists the equations and draws the backward search tree for the one
picked.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def ops_for(target, nums, cat):
    """One operator list that makes nums give target, or None; plus nodes visited."""
    visited = 0

    def back(t, i):  # nums[0..i] must make t
        nonlocal visited
        visited += 1
        n = nums[i]
        if i == 0:
            return [] if t == n else None
        if cat:
            s, ns = str(t), str(n)
            if len(s) > len(ns) and s.endswith(ns):
                r = back(int(s[:-len(ns)]), i - 1)
                if r is not None:
                    return r + ["||"]
        if t % n == 0:
            r = back(t // n, i - 1)
            if r is not None:
                return r + ["*"]
        if t > n:
            r = back(t - n, i - 1)
            if r is not None:
                return r + ["+"]
        return None

    return back(target, len(nums) - 1), visited


def dataset(path):
    eqs = []
    for line in open(path):
        if line.strip():
            t, rest = line.split(":")
            eqs.append((int(t), list(map(int, rest.split()))))
    out, totals = [], [0, 0]
    for t, nums in eqs:
        o1, v1 = ops_for(t, nums, False)
        o2, v2 = ops_for(t, nums, True)
        totals[0] += t if o1 is not None else 0
        totals[1] += t if o2 is not None else 0
        out.append({"t": str(t), "nums": nums, "ops": [o1, o2], "visited": [v1, v2]})
    return out, totals


recorded = re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day07.txt"), encoding="utf-8").read())
ex, ex_tot = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex_tot == [3749, 11387], ex_tot  # the puzzle's example totals
inp, tot = dataset(os.path.join(DAY_DIR, "input.txt"))
assert [str(x) for x in tot] == recorded, (tot, recorded)
print("example", ex_tot, "input", tot)

data = {"example": {"name": "example", "eqs": ex, "answers": [str(x) for x in ex_tot]},
        "input": {"name": "input", "eqs": inp, "answers": [str(x) for x in tot]}}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "bridge-repair.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
