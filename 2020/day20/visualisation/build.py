"""Build jigsaw.html for 2020 Day 20.

day20.py needs click and boltons, which are not installed here, so this
solves the day afresh with numpy and checks the answers recorded in
day20.txt and the example's 20899048083289 and 273 (test.txt):

1. Every tile has four edges. Two tiles fit where an edge of one equals an
   edge of the other, read either way round (a tile may be flipped). In
   these puzzles each inner edge matches exactly one other tile, so the
   corner tiles are the ones with only two matching edges: part 1 is the
   product of their IDs.
2. Assemble the image: take a corner and turn it so its two unmatched
   edges face up and left. Then fill the grid row by row: the next tile is
   the one sharing the right edge of the tile to its left (or, at the start
   of a row, the bottom edge of the tile above), turned and flipped (8 ways)
   until that edge lines up.
3. Strip every tile's border and join the insides into one image.
4. Look for the sea monster in all 8 orientations of the image; only one has
   any. Part 2 counts the # cells that are not part of a monster.

For the page the build keeps each tile's place, the orientation it was put
in, the image, and the cells of every monster.
"""
import json
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
MONSTER = ["                  # ", "#    ##    ##    ###", " #  #  #  #  #  #   "]
MCELLS = [(r, c) for r, row in enumerate(MONSTER) for c, ch in enumerate(row) if ch == "#"]


def orientations(a):
    for k in range(4):
        r = np.rot90(a, k)
        yield r
        yield np.fliplr(r)


def edges(a):  # top, right, bottom, left, each read left-to-right / top-to-bottom
    return ["".join(a[0]), "".join(a[:, -1]), "".join(a[-1]), "".join(a[:, 0])]


def solve(path):
    tiles = {}
    for block in open(path).read().strip().split("\n\n"):
        head, *rows = block.split("\n")
        tiles[int(head[5:-1])] = np.array([list(r) for r in rows])
    owners = {}
    for t, a in tiles.items():  # step 1
        for e in edges(a):
            owners.setdefault(min(e, e[::-1]), []).append(t)
    assert all(len(v) <= 2 for v in owners.values())
    matched = {t: sum(len(owners[min(e, e[::-1])]) == 2 for e in edges(a)) for t, a in tiles.items()}
    corners = sorted(t for t, m in matched.items() if m == 2)
    part1 = int(np.prod(corners, dtype=object))

    n = int(round(len(tiles) ** 0.5))
    free = lambda e: len(owners[min(e, e[::-1])]) == 1
    start = corners[0]
    first = next(k for k, o in enumerate(orientations(tiles[start])) if free(edges(o)[0]) and free(edges(o)[3]))  # step 2
    grid, place, used = {}, [], {start}
    grid[0, 0] = list(orientations(tiles[start]))[first]
    place.append({"id": start, "r": 0, "c": 0, "o": first})
    for r in range(n):
        for c in range(n):
            if (r, c) == (0, 0):
                continue
            if c:
                want, side, other = edges(grid[r, c - 1])[1], 3, None
            else:
                want, side = edges(grid[r - 1, c])[2], 0
            key = min(want, want[::-1])
            t = next(x for x in owners[key] if x not in used)
            k, o = next((k, o) for k, o in enumerate(orientations(tiles[t])) if edges(o)[side] == want)
            if c and r:
                assert edges(o)[0] == edges(grid[r - 1, c])[2]
            grid[r, c] = o
            used.add(t)
            place.append({"id": t, "r": r, "c": c, "o": k})
    image = np.vstack([np.hstack([grid[r, c][1:-1, 1:-1] for c in range(n)]) for r in range(n)])  # step 3

    for k, im in enumerate(orientations(image)):  # step 4
        hits = [(i, j) for i in range(im.shape[0] - 2) for j in range(im.shape[1] - 19)
                if all(im[i + dr, j + dc] == "#" for dr, dc in MCELLS)]
        if hits:
            cells = {(i + dr, j + dc) for i, j in hits for dr, dc in MCELLS}
            part2 = int((im == "#").sum()) - len(cells)
            return {"n": n, "tiles": {str(t): ["".join(r) for r in a] for t, a in tiles.items()},
                    "matched": {str(t): m for t, m in matched.items()}, "place": place, "imageOrient": k,
                    "image": ["".join(r) for r in im], "monsters": hits, "answers": [str(part1), part2]}


ex = solve(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == ["20899048083289", 273], ex["answers"]
recorded = re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day20.txt"), encoding="utf-8").read())
inp = solve(os.path.join(DAY_DIR, "input.txt"))
assert [str(a) for a in inp["answers"]] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], len(ex["monsters"]), "monsters; input", inp["answers"], len(inp["monsters"]), "monsters")
data = {"example": ex, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "jigsaw.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
