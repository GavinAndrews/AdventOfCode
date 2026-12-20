import fileinput
import re

reindeer = []
for line in fileinput.input("input.txt"):
    m = re.match(r"(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds\.", line)
    if m:
        reindeer.append((m[1], int(m[2]), int(m[3]), int(m[4])))

RACE = 2503

# Part 1: after 2503 seconds, how far has the winning reindeer gone?
#
# 1. A reindeer repeats a cycle of flying for `fly` seconds then resting for
#    `rest`. In t seconds it completes t // (fly + rest) cycles, plus up to
#    `fly` seconds of flying in the cycle it is partway through.
#
# Part 2: each second, every reindeer in the lead (at that moment) scores a
# point. What is the winner's score?
#
# 2. Work out every reindeer's distance after each second 1..2503, award a
#    point to each that equals the best distance, and add them up.


def distance(speed, fly, rest, t):  # step 1
    cycles, partial = divmod(t, fly + rest)
    return speed * (cycles * fly + min(partial, fly))


print("Part 1:", max(distance(*r[1:], RACE) for r in reindeer))

points = [0] * len(reindeer)
for t in range(1, RACE + 1):  # step 2
    dists = [distance(*r[1:], t) for r in reindeer]
    lead = max(dists)
    for i, d in enumerate(dists):
        points[i] += d == lead
print("Part 2:", max(points))
