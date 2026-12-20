import fileinput
import re

import numpy as np

# Part 1: how many square inches of fabric are in two or more claims?
#
# 1. Paint every claim onto a 1000 x 1000 numpy array of counts (each claim
#    is one slice += 1) and count the cells above 1.
#
# Part 2: the ID of the only claim that overlaps no other: every cell of
# its rectangle has count exactly 1.

def read_claims(path):
    return [tuple(map(int, re.findall(r"\d+", line))) for line in fileinput.input(path) if line.strip()]


def paint(claims):
    fabric = np.zeros((1000, 1000), dtype=np.int32)
    for _, x, y, w, h in claims:
        fabric[y:y + h, x:x + w] += 1  # step 1
    return fabric


def solve(claims):
    fabric = paint(claims)
    return int((fabric > 1).sum()), next(i for i, x, y, w, h in claims if (fabric[y:y + h, x:x + w] == 1).all())


if __name__ == '__main__':
    assert solve(read_claims("test.txt")) == (4, 3)
    part1, part2 = solve(read_claims("input.txt"))
    print("Part 1:", part1)
    print("Part 2:", part2)
