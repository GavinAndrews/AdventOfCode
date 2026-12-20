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

def read_row(path):
    with open(path) as f:
        return f.read().strip()


def safe_tiles(first, rows, trace=None):
    """trace(row) sees each row as an int, bit i set for a trap at i."""
    width = len(first)
    mask = (1 << width) - 1
    row = sum(1 << i for i, ch in enumerate(first) if ch == "^")
    safe = 0
    for _ in range(rows):
        if trace is not None:
            trace(row)
        safe += width - row.bit_count()
        row = ((row << 1) ^ (row >> 1)) & mask  # step 2
    return safe


if __name__ == '__main__':
    assert safe_tiles(read_row("test.txt"), 3) == 6
    assert safe_tiles(read_row("test2.txt"), 10) == 38
    first = read_row("input.txt")
    print("Part 1:", safe_tiles(first, 40))
    print("Part 2:", safe_tiles(first, 400_000))
