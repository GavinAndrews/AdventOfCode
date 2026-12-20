import fileinput
import re

machines = [tuple(map(int, re.findall(r"\d+", block))) for block in "".join(fileinput.input("input.txt")).split("\n\n") if block.strip()]

# Part 1: the fewest tokens to win every prize that can be won (A costs 3,
# B costs 1).
#
# 1. Pressing A a times and B b times reaches (a*ax + b*bx, a*ay + b*by).
#    Matching the prize is two linear equations in a and b. Unless the two
#    buttons point the same way (determinant 0, which never happens in the
#    input: the assert checks), there is exactly one solution, by Cramer's
#    rule. The prize is winnable when that solution is whole and not
#    negative, and then the cost is simply 3a + b.
#
# Part 2: the same with 10,000,000,000,000 added to every prize position.
# The same formula; Python's integers don't mind the size.


def tokens(ax, ay, bx, by, px, py):
    det = ax * by - ay * bx
    assert det != 0
    a, ra = divmod(px * by - py * bx, det)  # step 1
    b, rb = divmod(ax * py - ay * px, det)
    return 3 * a + b if ra == rb == 0 and a >= 0 and b >= 0 else 0


SHIFT = 10_000_000_000_000
print("Part 1:", sum(tokens(*m) for m in machines))
print("Part 2:", sum(tokens(*m[:4], m[4] + SHIFT, m[5] + SHIFT) for m in machines))
