import numpy as np

INPUT_FILE = 'input.txt'
SIZE = 300

# 1. The power grid.
#    Cell (x, y), 1-based, has rack ID r = x + 10, and its power is the hundreds
#    digit of (r * y + serial) * r, less 5. numpy builds all 90,000 cells at once:
#    grid[y - 1, x - 1] is cell (x, y).
#
# 2. Square sums from a prefix-sum table.
#    Adding up every k x k square cell by cell would cost k^2 per square. Over
#    all sizes that is about 300^5 / 30 additions, far too many. Instead, build
#    P with P[j, i] = the sum of every cell above and to the left of (i, j).
#    The square from (x, y) to (x + k - 1, y + k - 1) is then
#        P[y+k-1, x+k-1] - P[y-1, x+k-1] - P[y+k-1, x-1] + P[y-1, x-1],
#    four look-ups whatever the size. The two strips taken away overlap in the
#    top-left corner, which was taken away twice, so it is added back once.
#    P gets an extra row and column of zeros so the "- 1" edges need no checks.
#
# 3. Every size in one go.
#    For one size k, the four corners of every square are four shifted slices
#    of P, so one numpy expression gives the whole (301 - k) x (301 - k) array
#    of square sums, and argmax finds the best. Part 1 is k = 3. Part 2 tries
#    every k from 1 to 300 and keeps the best overall: 300 array operations.


def power_grid(serial):
    x = np.arange(1, SIZE + 1)
    y = np.arange(1, SIZE + 1)[:, None]
    rack = x + 10
    return (rack * y + serial) * rack // 100 % 10 - 5  # step 1


def prefix_sums(grid):
    p = np.zeros((SIZE + 1, SIZE + 1), dtype=np.int64)
    p[1:, 1:] = grid.cumsum(0).cumsum(1)  # step 2
    return p


def best_square(p, k):
    n = SIZE - k + 1
    sums = p[k:, k:] - p[:n, k:] - p[k:, :n] + p[:n, :n]  # step 3: every k x k square at once
    j, i = np.unravel_index(sums.argmax(), sums.shape)
    return int(sums[j, i]), i + 1, j + 1


def solve(serial):
    p = prefix_sums(power_grid(serial))
    _, x, y = best_square(p, 3)
    part1 = f"{x},{y}"
    total, x, y, k = max(best_square(p, k) + (k,) for k in range(1, SIZE + 1))
    part2 = f"{x},{y},{k}"
    return part1, part2


if __name__ == '__main__':
    # The puzzle's examples: single cells, then the best squares for serials 18 and 42.
    assert power_grid(8)[5 - 1, 3 - 1] == 4
    assert power_grid(57)[79 - 1, 122 - 1] == -5
    assert power_grid(39)[196 - 1, 217 - 1] == 0
    assert power_grid(71)[153 - 1, 101 - 1] == 4
    assert solve(18) == ("33,45", "90,269,16")
    assert solve(42) == ("21,61", "232,251,12")

    serial = int(open(INPUT_FILE).read().strip())
    part1, part2 = solve(serial)
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
