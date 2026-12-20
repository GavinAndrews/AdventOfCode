import fileinput
import itertools
from collections import Counter

ids = [line.strip() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the checksum: (IDs with some letter exactly twice) x (IDs with
# some letter exactly three times).
#
# Part 2: the letters shared by the two IDs that differ in exactly one
# position.
#
# 1. Compare every pair of IDs (250 IDs is about 31,000 pairs).

counts = [set(Counter(i).values()) for i in ids]
print("Part 1:", sum(2 in c for c in counts) * sum(3 in c for c in counts))

for a, b in itertools.combinations(ids, 2):
    same = [x for x, y in zip(a, b) if x == y]
    if len(same) == len(a) - 1:
        print("Part 2:", "".join(same))
        break
