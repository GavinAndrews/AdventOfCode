"""Build beacon-exclusion.html for 2022 Day 15.

day15.py uses shapely, which is not installed here, so this solves the day
afresh and checks the answers recorded in day15.txt and the example's 26
and 56000011 (row 10, square 0..20):

1. Each sensor rules out a diamond: every point within its Manhattan distance
   r to its nearest beacon. A row y cuts the diamond in the interval
   [sx - (r - |y - sy|), sx + (r - |y - sy|)].
2. Part 1 merges those intervals on the row and counts the points covered,
   less any beacon actually on the row.
3. Part 2: there is exactly one uncovered point in the square, so it must sit
   just outside the edges of several diamonds. Every diamond edge lies on a
   line x + y = a or x - y = b; the point lies on lines one step beyond the
   edges, so try every crossing of such an "a" line and "b" line and keep the
   one no sensor covers.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def parse(path):
    out = []
    for line in open(path):
        n = list(map(int, re.findall(r"-?\d+", line)))
        if n:
            sx, sy, bx, by = n
            out.append([sx, sy, bx, by, abs(sx - bx) + abs(sy - by)])
    return out


def part1(s, y):  # steps 1 and 2
    iv = sorted((sx - (r - abs(y - sy)), sx + (r - abs(y - sy))) for sx, sy, _, _, r in s if r >= abs(y - sy))
    total, end = 0, None
    for a, b in iv:
        if end is None or a > end:
            total += b - a + 1
            end = b
        elif b > end:
            total += b - end
            end = b
    on_row = {bx for _, _, bx, by, _ in s if by == y}
    return total - len(on_row)


def part2(s, size):  # step 3
    A = {sx + sy + d for sx, sy, _, _, r in s for d in (r + 1, -r - 1)}
    B = {sx - sy + d for sx, sy, _, _, r in s for d in (r + 1, -r - 1)}
    for a in A:
        for b in B:
            if (a + b) % 2:
                continue
            x, y = (a + b) // 2, (a - b) // 2
            if 0 <= x <= size and 0 <= y <= size and all(abs(x - sx) + abs(y - sy) > r for sx, sy, _, _, r in s):
                return x, y


def dataset(path, row, size):
    s = parse(path)
    x, y = part2(s, size)
    return {"sensors": s, "row": row, "size": size, "gap": [x, y], "answers": [part1(s, row), str(4000000 * x + y)]}


recorded = re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day15.txt"), encoding="utf-8").read())
ex = dataset(os.path.join(DAY_DIR, "test.txt"), 10, 20)
assert ex["answers"] == [26, "56000011"], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"), 2000000, 4000000)
assert [str(inp["answers"][0]), inp["answers"][1]] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], inp["gap"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "beacon-exclusion.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
