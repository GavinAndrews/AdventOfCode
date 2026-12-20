import fileinput
import re

row, column = map(int, re.findall(r"\d+", "".join(fileinput.input("input.txt"))))

# Part 1 (the only part): the code at (row, column) of the manual's grid.
#
# 1. The grid is filled along diagonals: diagonal d (where row + column =
#    d + 1) holds d codes, starting at the bottom-left. So (row, column) is
#    code number (d - 1) d / 2 + column, with d = row + column - 1.
# 2. Each code is the previous one times 252533, mod 33554393, so the n-th
#    code is 20151125 * 252533^(n - 1) mod 33554393: Python's three-argument
#    pow does that power quickly.

d = row + column - 1
n = (d - 1) * d // 2 + column  # step 1
print("Part 1:", 20151125 * pow(252533, n - 1, 33554393) % 33554393)  # step 2
