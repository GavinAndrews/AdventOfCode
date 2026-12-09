"""Build board.html: run ../day09.py, replay its solve while recording the order in which
tiles get their shape, and inject that into template.html.

Run from anywhere:  python build.py
"""
import json
import os
import runpy
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)

os.chdir(DAY_DIR)  # day09.py reads input.txt from the current directory
ns = runpy.run_path("day09.py")
tiles, neighbours, start = ns["tiles"], ns["neighbours"], ns["start"]
NAMES, SHAPES, COST, OPPOSITE = ns["NAMES"], ns["SHAPES"], ns["COST"], ns["OPPOSITE"]
grid, width, height = ns["grid"], ns["width"], ns["height"]
module = ns["solve"].__globals__  # the namespace solve() really looks things up in

INTACT, PART1, PART2 = 0, 1, 2
state = {"phase": PART1, "round": 0}
solved = []  # (tile, phase, loop-rule round) in the order tiles got down to one shape
cuts = []  # (tile, direction, number of tiles solved so far) for each edge the loop rule cut


def single(mask):
    return mask and mask & (mask - 1) == 0


class Recording(list):
    """A board that notes each tile as it gets down to one shape."""

    def __setitem__(self, t, mask):
        before = self[t]
        super().__setitem__(t, mask)
        if not single(before) and single(mask):
            solved.append((t, state["phase"], state["round"]))


original_loop_rule = module["apply_loop_rule"]


def recording_loop_rule(possible):
    state["phase"] = PART2
    state["round"] += 1
    changed = original_loop_rule(possible)
    for end, t in zip(changed[::2], changed[1::2]):  # it reports each cut as a pair of tiles
        d = next(d for d, n in neighbours[end].items() if n == t)
        cuts.append((end, d, len(solved)))
    return changed


module["apply_loop_rule"] = recording_loop_rule

# Part 1 on its own, to check the replay below agrees with it.
part1 = start[:]
module["propagate"](part1, deque(tiles))

board = Recording(start)
solutions = module["solve"](board)
assert len(solutions) == 1 and solutions[0] is board, "the solve had to guess; this replay can't show that"
final = {t: NAMES[board[t].bit_length() - 1] for t in tiles}
assert {t for t, phase, _ in solved if phase == PART1} == {t for t in tiles if single(part1[t]) and not single(start[t])}

# Position of every tile along the loop, starting from the top-left-most tile.
order = {}
previous, t = None, tiles[0]
while t not in order:
    order[t] = len(order)
    step = [neighbours[t][d] for d in SHAPES[final[t]] if neighbours[t][d] != previous]
    previous, t = t, step[0]
assert len(order) == len(tiles)

when = {t: 0 for t in tiles if single(start[t])}
how = {t: INTACT for t in when}
for k, (t, phase, _) in enumerate(solved, 1):
    when[t], how[t] = k, phase


def factor(t):
    return 1 + t // width + 1000 * (t % width)


part1_total = sum(COST[final[t]] * factor(t) for t in tiles if how[t] != PART2)
part2_total = sum(COST[final[t]] * factor(t) for t in tiles)

cells = height * width
data = {
    "width": width,
    "height": height,
    "input": grid,
    # Per cell, row by row: final shape ('#' for obstructions), how it was found, when, and
    # its place along the loop.
    "shape": "".join(final.get(i, "#") for i in range(cells)),
    "how": "".join(str(how[i]) if i in how else "#" for i in range(cells)),
    "when": [when.get(i, -1) for i in range(cells)],
    "loop": [order.get(i, -1) for i in range(cells)],
    # For each solved tile in turn, the loop-rule round it came in (0 = before the loop rule).
    "round": [r for _, _, r in solved],
    "cuts": [[t, d, k] for t, d, k in cuts],
    "part1End": sum(1 for _, phase, _ in solved if phase == PART1),
    "rounds": state["round"],
    "cost": COST,
    "totals": [part1_total, part2_total],
}
assert data["totals"] == [ns["print_time"](part1), ns["print_time"](board)]

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
with open(os.path.join(HERE, "board.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

counts = [sum(1 for t in tiles if how[t] == k) for k in (INTACT, PART1, PART2)]
print(f"{len(tiles)} tiles: {counts[0]} intact, {counts[1]} by part 1 deduction, {counts[2]} once the loop rule joined in")
print(f"{state['round']} loop-rule rounds, {len(cuts)} edges cut")
print("wrote", os.path.join(HERE, "board.html"))
