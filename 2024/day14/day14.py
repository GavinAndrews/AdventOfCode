import fileinput
import math
import re
from statistics import pvariance

robots = [tuple(map(int, re.findall(r"-?\d+", line))) for line in fileinput.input("input.txt") if line.strip()]
W, H = 101, 103

# Part 1: the safety factor after 100 seconds: multiply together the number
# of robots in each quadrant (robots on the middle lines don't count).
#
# 1. Robots wrap at the edges, so after t seconds one is at
#    ((px + t*vx) mod W, (py + t*vy) mod H).
#
# Part 2: the first second at which the robots draw a Christmas tree.
#
# 2. The tree is a tight cluster, so at that moment the spread of the
#    robots' x positions is unusually small, and so is the spread of their
#    y positions. x repeats every W seconds and y every H seconds, so find
#    the time in 0..W-1 with the smallest x variance, and in 0..H-1 the
#    smallest y variance.
# 3. The tree appears at the t matching both, mod W and mod H: W and H are
#    prime, so the Chinese remainder theorem gives one t below W * H.

positions = [((px + 100 * vx) % W, (py + 100 * vy) % H) for px, py, vx, vy in robots]
quadrants = [0] * 4
for x, y in positions:
    if x != W // 2 and y != H // 2:
        quadrants[(x > W // 2) + 2 * (y > H // 2)] += 1
print("Part 1:", math.prod(quadrants))

tx = min(range(W), key=lambda t: pvariance([(px + t * vx) % W for px, _, vx, _ in robots]))  # step 2
ty = min(range(H), key=lambda t: pvariance([(py + t * vy) % H for _, py, _, vy in robots]))
t = (tx + (ty - tx) * pow(W, -1, H) % H * W) % (W * H)  # step 3: t = tx mod W, t = ty mod H
print("Part 2:", t)
