import fileinput

rows = [line.strip() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the first step on which no sea cucumber moves.
#
# 1. Keep the two herds as sets of (row, column): east-facing and
#    south-facing. The map wraps, so the space ahead of (r, c) is
#    (r, (c + 1) % width) for the east herd and ((r + 1) % height, c) for
#    the south herd.
# 2. A herd moves "simultaneously": every cucumber looks first, then all
#    the ones facing an empty space move. Building the new set from the old
#    sets (never updating as we go) gives exactly that.
# 3. One step is the east herd, then the south herd, which looks at the map
#    after the east herd has moved.
# 4. Repeat until a step moves nobody; the answer is that step's number.
#    Simple simulation is enough (a few hundred steps on a 137 x 139 map).

H, W = len(rows), len(rows[0])
east = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == ">"}
south = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "v"}


def move(herd, other, ahead):  # step 2
    """Move every member of herd whose space ahead is free; return (new herd, how many moved)."""
    new, moved = set(), 0
    for p in herd:
        q = ahead(p)
        if q in herd or q in other:
            new.add(p)
        else:
            new.add(q)
            moved += 1
    return new, moved


def step(east, south):  # step 3
    east, m1 = move(east, south, lambda p: (p[0], (p[1] + 1) % W))
    south, m2 = move(south, east, lambda p: ((p[0] + 1) % H, p[1]))
    return east, south, m1 + m2


n = 0
while True:  # step 4
    n += 1
    east, south, moved = step(east, south)
    if not moved:
        break
print("Part 1:", n)
