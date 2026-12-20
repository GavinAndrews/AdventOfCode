import fileinput
import itertools
from collections import Counter

# Part 1: the checksum: (IDs with some letter exactly twice) x (IDs with
# some letter exactly three times).
#
# Part 2: the letters shared by the two IDs that differ in exactly one
# position.
#
# 1. Compare every pair of IDs (250 IDs is about 31,000 pairs).

def read_ids(path):
    return [line.strip() for line in fileinput.input(path) if line.strip()]


def part1(ids):
    counts = [set(Counter(i).values()) for i in ids]
    return sum(2 in c for c in counts) * sum(3 in c for c in counts)


def part2(ids):
    for a, b in itertools.combinations(ids, 2):  # step 1
        same = [x for x, y in zip(a, b) if x == y]
        if len(same) == len(a) - 1:
            return "".join(same)


if __name__ == '__main__':
    assert part1(read_ids("test.txt")) == 12 and part2(read_ids("test2.txt")) == "fgij"
    ids = read_ids("input.txt")
    print("Part 1:", part1(ids))
    print("Part 2:", part2(ids))
