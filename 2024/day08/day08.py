import fileinput
import itertools
import math
from collections import defaultdict

grid = [line.strip() for line in fileinput.input("input.txt") if line.strip()]
H, W = len(grid), len(grid[0])
antennas = defaultdict(list)
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch != ".":
            antennas[ch].append((r, c))

# Part 1: how many map positions hold an antinode?
#
# 1. For each pair of antennas on the same frequency, A and B, the
#    antinodes are A - (B - A) and B + (B - A): in line with them, twice as
#    far from one as the other. Keep those on the map, in a set.
#
# Part 2: antinodes are now every map position exactly in line with two
# same-frequency antennas.
#
# 2. Walk from A in steps of (B - A) / gcd both ways while still on the map.
#    (Dividing by the gcd also catches grid points in between the two
#    antennas, should a pair's offset have a common factor.)


def on_map(r, c):
    return 0 <= r < H and 0 <= c < W


simple, line = set(), set()
for spots in antennas.values():
    for (r1, c1), (r2, c2) in itertools.combinations(spots, 2):
        dr, dc = r2 - r1, c2 - c1
        for p in ((r1 - dr, c1 - dc), (r2 + dr, c2 + dc)):  # step 1
            if on_map(*p):
                simple.add(p)
        g = math.gcd(dr, dc)
        sr, sc = dr // g, dc // g
        for sign in (1, -1):  # step 2
            r, c = r1, c1
            while on_map(r, c):
                line.add((r, c))
                r, c = r + sign * sr, c + sign * sc
print("Part 1:", len(simple))
print("Part 2:", len(line))
