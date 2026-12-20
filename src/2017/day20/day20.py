import fileinput
import re
from collections import Counter

particles = [list(map(int, re.findall(r"-?\d+", line))) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: which particle stays closest to the origin in the long run?
#
# 1. In the long run acceleration wins: the particle with the smallest
#    acceleration (Manhattan size) ends up closest. Ties would be settled by
#    velocity, but the assert checks there is a single smallest.
#
# Part 2: how many particles are left once all collisions are resolved?
#
# 2. Each tick: velocity += acceleration, then position += velocity, then
#    remove every particle sharing a position with another. Run until no
#    collision has happened for a long while (here, 1,000 quiet ticks).

size = lambda v: sum(map(abs, v))
accel = [size(p[6:]) for p in particles]
assert accel.count(min(accel)) == 1  # step 1
print("Part 1:", accel.index(min(accel)))

alive = {i: p[:] for i, p in enumerate(particles)}
quiet = 0
while quiet < 1000:  # step 2
    for p in alive.values():
        for k in range(3):
            p[3 + k] += p[6 + k]
            p[k] += p[3 + k]
    where = Counter(tuple(p[:3]) for p in alive.values())
    crashed = [i for i, p in alive.items() if where[tuple(p[:3])] > 1]
    for i in crashed:
        del alive[i]
    quiet = 0 if crashed else quiet + 1
print("Part 2:", len(alive))
