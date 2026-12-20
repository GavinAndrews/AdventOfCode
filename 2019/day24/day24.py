INPUT_FILE = 'input.txt'

# The rule, both parts: a bug dies unless exactly one neighbour has a bug, and
# an empty tile becomes infested when one or two neighbours have bugs.
#
# Part 1: one 5x5 grid.
# 1. 25 tiles fit in one integer, tile i (row by row) as bit i. That integer is
#    already the biodiversity rating, since tile i is worth 2^i.
# 2. Step minute by minute and keep every layout seen in a set. The grid has
#    only 2^25 layouts, so one must come round again; the first repeat is the
#    answer.
#
# Part 2: the grids are recursive. The middle tile of every grid is a whole
#    grid one level down, and each grid sits in the middle of the one above.
# 3. Keep the bugs as a set of (level, row, col); empty space costs nothing,
#    and the levels grow outwards as the bugs spread.
# 4. Neighbours of (level, r, c), looking in each of the 4 directions:
#    - off the edge of the grid: the tile next to the middle on that side,
#      one level up (the outer grid);
#    - onto the middle tile (2, 2): the whole edge of the grid one level down
#      that faces us, 5 tiles;
#    - otherwise: the plain neighbour on the same level.
#    So an edge tile has 4 neighbours, a tile next to the middle has 8.
# 5. Each minute, count the bug neighbours of every bug and of every tile next
#    to a bug (only those can change), then apply the rule. After 200 minutes,
#    count the bugs. The bugs move out by at most one level a minute, so the
#    sets stay small.

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def read(fname):
    rows = [l.strip() for l in open(fname) if l.strip()]
    return {(r, c) for r in range(5) for c in range(5) if rows[r][c] == "#"}


def alive(bug, n):
    return n == 1 if bug else n in (1, 2)


def part1(bugs):
    grid = sum(1 << (r * 5 + c) for r, c in bugs)  # step 1
    seen = set()
    while grid not in seen:  # step 2
        seen.add(grid)
        new = 0
        for r in range(5):
            for c in range(5):
                n = sum(1 for dr, dc in DIRS if 0 <= r + dr < 5 and 0 <= c + dc < 5 and grid >> ((r + dr) * 5 + c + dc) & 1)
                if alive(grid >> (r * 5 + c) & 1, n):
                    new |= 1 << (r * 5 + c)
        grid = new
    return grid


def neighbours(level, r, c):  # step 4
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < 5 and 0 <= nc < 5):
            yield level - 1, 2 + dr, 2 + dc  # out to the grid around this one
        elif (nr, nc) == (2, 2):
            for k in range(5):  # into the grid inside: its edge that faces us
                if dr:
                    yield level + 1, 0 if dr == 1 else 4, k
                else:
                    yield level + 1, k, 0 if dc == 1 else 4
        else:
            yield level, nr, nc


def part2(start, minutes=200):
    bugs = {(0, r, c) for r, c in start}  # step 3
    for _ in range(minutes):
        counts = {}
        for bug in bugs:  # step 5: every bug adds one to each of its neighbours
            for t in neighbours(*bug):
                counts[t] = counts.get(t, 0) + 1
        bugs = {t for t in bugs | counts.keys() if alive(t in bugs, counts.get(t, 0))}
    return len(bugs)


if __name__ == '__main__':
    example = read('test.txt')
    assert part1(example) == 2129920
    assert part2(example, 10) == 99
    assert sum(1 for _ in neighbours(0, 0, 0)) == 4 and sum(1 for _ in neighbours(0, 1, 2)) == 8

    bugs = read(INPUT_FILE)
    print(f"Part 1: {part1(bugs)}")
    print(f"Part 2: {part2(bugs)}")
