import fileinput

first = next(line.strip() for line in fileinput.input("input.txt") if line.strip())

# Part 1: the number of safe tiles in 40 rows, starting with the given row.
#
# 1. The puzzle's four trap rules all come down to: a tile is a trap when
#    exactly one of the tiles above-left and above-right is a trap (the
#    tile directly above doesn't matter). Off the edge counts as safe.
# 2. Hold a row as an int with bit i set for a trap at i. Then the next row
#    is (row << 1) ^ (row >> 1), trimmed to the row's width: one operation
#    per row however wide it is.
#
# Part 2: the same for 400,000 rows (a couple of seconds this way).

WIDTH = len(first)
MASK = (1 << WIDTH) - 1


def safe_tiles(rows):
    row = sum(1 << i for i, ch in enumerate(first) if ch == "^")
    safe = 0
    for _ in range(rows):
        safe += WIDTH - row.bit_count()
        row = ((row << 1) ^ (row >> 1)) & MASK  # step 2
    return safe


print("Part 1:", safe_tiles(40))
print("Part 2:", safe_tiles(400_000))
