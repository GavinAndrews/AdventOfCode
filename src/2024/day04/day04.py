import fileinput

grid = [line.strip() for line in fileinput.input("input.txt") if line.strip()]
H, W = len(grid), len(grid[0])

# Part 1: how many times does XMAS appear: in any of 8 directions, and
# overlapping allowed?
#
# 1. From every X, try each of the 8 directions and read 4 letters.
#
# Part 2: how many X-MASes: an A with MAS (either way round) on both
# diagonals through it?
#
# 2. For every A not on the edge, each diagonal's two ends must be one M and
#    one S.


def at(r, c):
    return grid[r][c] if 0 <= r < H and 0 <= c < W else ""


DIRS = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]
print("Part 1:", sum("".join(at(r + k * dr, c + k * dc) for k in range(4)) == "XMAS"
                     for r in range(H) for c in range(W) if grid[r][c] == "X" for dr, dc in DIRS))
print("Part 2:", sum({at(r - 1, c - 1), at(r + 1, c + 1)} == {"M", "S"} == {at(r - 1, c + 1), at(r + 1, c - 1)}
                     for r in range(H) for c in range(W) if grid[r][c] == "A"))  # step 2
