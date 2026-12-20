"""Build conway-cubes.html for 2020 Day 17.

day17.py convolves with scipy, which is not installed here, so this runs the
same idea with numpy alone and checks the answers recorded in day17.txt and
the example's 112 and 848. (test.txt here holds Day 16's tickets, so the
example .#. / ..# / ### is written in below, from the puzzle text.)

1. Keep the pocket dimension as a 0/1 array with one axis per dimension:
   the slice from the input plus length-1 axes for z (and w).
2. Each cycle, pad the array by one on every side, and count every cell's
   active neighbours by adding up the array shifted by each of the 3^d - 1
   offsets (scipy's convolve with a hollow 3x3x3 kernel does the same).
3. An active cell stays active with 2 or 3 active neighbours; an inactive
   one becomes active with exactly 3.
4. After 6 cycles count the active cells, in 3 dimensions for part 1 and 4
   for part 2.
"""
import itertools
import json
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
EXAMPLE = ".#.\n..#\n###"


def evolve(a, n=6):
    for _ in range(n):
        a = np.pad(a, 1)  # step 2
        p = np.pad(a, 1)
        count = sum(p[tuple(slice(1 + d, p.shape[i] - 1 + d) for i, d in enumerate(off))]
                    for off in itertools.product((-1, 0, 1), repeat=a.ndim) if any(off))
        a = (((a == 1) & ((count == 2) | (count == 3))) | ((a == 0) & (count == 3))).astype(int)  # step 3
    return a


def dataset(text):
    a0 = (np.array([list(r) for r in text.strip().splitlines()]) == "#").astype(int)
    return {"grid": text.strip().splitlines(), "answers": [int(evolve(a0[..., None]).sum()), int(evolve(a0[..., None, None]).sum())]}  # steps 1, 4


ex = dataset(EXAMPLE)
assert ex["answers"] == [112, 848], ex["answers"]
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day17.txt"), encoding="utf-8").read())]
inp = dataset(open(os.path.join(DAY_DIR, "input.txt")).read())
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])
data = {"example": ex, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "conway-cubes.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
