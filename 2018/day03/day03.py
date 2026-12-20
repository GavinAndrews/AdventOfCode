import fileinput
import re

import numpy as np

claims = [tuple(map(int, re.findall(r"\d+", line))) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: how many square inches of fabric are in two or more claims?
#
# 1. Paint every claim onto a 1000 x 1000 numpy array of counts (each claim
#    is one slice += 1) and count the cells above 1.
#
# Part 2: the ID of the only claim that overlaps no other: every cell of
# its rectangle has count exactly 1.

fabric = np.zeros((1000, 1000), dtype=np.int32)
for _, x, y, w, h in claims:
    fabric[y:y + h, x:x + w] += 1
print("Part 1:", int((fabric > 1).sum()))
print("Part 2:", next(i for i, x, y, w, h in claims if (fabric[y:y + h, x:x + w] == 1).all()))
