"""Build blizzard-basin.html for 2022 Day 24.

day24.py builds a networkx graph over (minute, square) for 1000 minutes,
which takes about half a minute and keeps no route, so this solves the day
afresh and checks the answers recorded in day24.txt and the worked example's
(test2.txt) 18 and 54:

1. A blizzard moving across a row of width w is at column (c + t) mod w at
   minute t (or c - t), so whether a square is clear at minute t is a
   lookup, with no need to move the blizzards.
2. Keep the set of every square the expedition could be on after t minutes.
   The next set is those squares and their four neighbours, less any a
   blizzard is entering. The first minute the goal is in the set is the
   shortest time.
3. Part 2 goes there, back to the start for the snacks, and there again,
   each leg starting from the single square where the last one ended.

The page repeats the search in JavaScript and traces one route back.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def legs(rows):
    H, W = len(rows) - 2, len(rows[0]) - 2
    inner = [r[1:-1] for r in rows[1:-1]]
    start, goal = (-1, 0), (H, W - 1)

    def clear(r, c, t):  # step 1
        if (r, c) in (start, goal):
            return True
        if not (0 <= r < H and 0 <= c < W):
            return False
        return (inner[r][(c - t) % W] != ">" and inner[r][(c + t) % W] != "<"
                and inner[(r - t) % H][c] != "v" and inner[(r + t) % H][c] != "^")

    def leg(a, b, t):  # step 2
        now = {a}
        while b not in now:
            t += 1
            now = {(r + dr, c + dc) for r, c in now for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))
                   if clear(r + dr, c + dc, t)}
        return t

    t1 = leg(start, goal, 0)
    t2 = leg(goal, start, t1)  # step 3
    t3 = leg(start, goal, t2)
    return [t1, t2, t3]


def dataset(path):
    rows = [l.rstrip("\n") for l in open(path) if l.strip()]
    ts = legs(rows)
    return {"rows": rows, "legs": ts, "answers": [ts[0], ts[2]]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day24.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test2.txt"))  # test.txt is the small demonstration valley
assert ex["answers"] == [18, 54], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["legs"], "input", inp["legs"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "blizzard-basin.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
