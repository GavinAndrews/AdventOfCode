import fileinput

import numpy as np

grid = {(r, c): ch for r, line in enumerate(fileinput.input("input.txt")) for c, ch in enumerate(line.strip())}
start = next(p for p, ch in grid.items() if ch == "S")

# Part 1: how many cheats (passing through walls for up to 2 moves) save at
# least 100 picoseconds?
#
# 1. The racetrack is a single path from S to E with no branches (the
#    assert checks each track cell has at most 2 track neighbours). Walk it
#    once and number its cells 0, 1, 2, ... in order.
# 2. A cheat jumps from track cell i to a later track cell j, taking the
#    Manhattan distance d between them (walls don't matter while cheating).
#    It saves (j - i) - d picoseconds. So count the pairs with d <= 2 and
#    j - i - d >= 100.
# 3. The path is ~9,000 cells, so do the pair count with numpy: for each i,
#    compare it with all later cells at once.
#
# Part 2: cheats may now last up to 20 moves. Same count with d <= 20.

track = {p for p, ch in grid.items() if ch != "#"}
nbrs = lambda p: [q for q in ((p[0] - 1, p[1]), (p[0] + 1, p[1]), (p[0], p[1] - 1), (p[0], p[1] + 1)) if q in track]
assert all(len(nbrs(p)) <= 2 for p in track)
path, prev = [start], None  # step 1
while len(path) < len(track):
    nxt = next(q for q in nbrs(path[-1]) if q != prev)
    prev = path[-1]
    path.append(nxt)
pos = np.array(path)


def cheats(longest, saving=100):
    count = 0
    for i in range(len(pos) - saving):  # step 3
        later = pos[i + saving:]
        d = np.abs(later - pos[i]).sum(axis=1)
        gained = np.arange(saving, len(pos) - i) - d  # j - i - d for every later j
        count += int(np.count_nonzero((d <= longest) & (gained >= saving)))
    return count


print("Part 1:", cheats(2))
print("Part 2:", cheats(20))
