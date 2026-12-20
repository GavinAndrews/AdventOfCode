"""Build unstable-diffusion.html for 2022 Day 23.

day23.py and day23b.py read files named differently from each other and need
a line uncommented for part 1, so this solves the day afresh and checks the
answers recorded in day23.txt and the example's 110 and 20:

1. Each round, an elf with no neighbour in the eight squares round it stays
   put. The others look north, south, west, east in turn (the first choice
   moves one place later every round) and propose a step to the first
   direction whose three squares ahead are all empty.
2. Elves move only where no other elf proposed the same square.
3. Part 1 counts the empty squares in the bounding box after 10 rounds;
   part 2 is the first round in which no elf moves.

The page runs the rounds itself in JavaScript.
"""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
LOOK = [((-1, -1), (-1, 0), (-1, 1)), ((1, -1), (1, 0), (1, 1)), ((-1, -1), (0, -1), (1, -1)), ((-1, 1), (0, 1), (1, 1))]
RING = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]


def run(elves):
    r, empty10 = 0, None
    while True:
        prop = {}
        for (y, x) in elves:  # step 1
            if not any((y + dy, x + dx) in elves for dy, dx in RING):
                continue
            for k in range(4):
                look = LOOK[(r + k) % 4]
                if not any((y + dy, x + dx) in elves for dy, dx in look):
                    prop[y, x] = (y + look[1][0], x + look[1][1])
                    break
        count = Counter(prop.values())
        moved = [(a, b) for a, b in prop.items() if count[b] == 1]  # step 2
        for a, b in moved:
            elves.remove(a)
            elves.add(b)
        r += 1
        if r == 10:  # step 3
            ys, xs = [y for y, _ in elves], [x for _, x in elves]
            empty10 = (max(ys) - min(ys) + 1) * (max(xs) - min(xs) + 1) - len(elves)
        if not moved:
            return empty10, r


def dataset(path):
    rows = [l.strip() for l in open(path) if l.strip()]
    elves = {(y, x) for y, row in enumerate(rows) for x, ch in enumerate(row) if ch == "#"}
    return {"rows": rows, "answers": list(run(elves))}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day23.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [110, 20], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "unstable-diffusion.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
