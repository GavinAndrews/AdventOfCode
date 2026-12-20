import fileinput
import re
from collections import Counter

steps = []
for line in fileinput.input("input.txt"):
    if line.strip():
        x1, x2, y1, y2, z1, z2 = map(int, re.findall(r"-?\d+", line))
        steps.append((line.startswith("on"), (x1, x2, y1, y2, z1, z2)))

# Part 1: follow the steps, but only count cubes with every coordinate in
# -50..50.
#
# 1. That region is 101^3, about a million cubes, so a set of cubes would
#    work here. But the real steps are hundreds of thousands of units wide,
#    and part 2 will surely drop the region. So count with whole cuboids
#    instead, never single cubes.
# 2. Overlaps are the problem: two "on" cuboids that overlap must not count
#    their shared part twice, and an "off" cuboid removes only what is on.
#    Inclusion-exclusion handles both. Keep a tally of signed cuboids: the
#    number of cubes on is the sum of (sign * volume) over the tally.
# 3. Adding a step's cuboid C: for every cuboid K already in the tally with
#    sign s, the overlap of C and K is counted s times too many once C is
#    added (or once C is cleared), so add the overlap with sign -s. Then, if
#    the step is "on", add C itself with sign +1. An "off" step adds only
#    the corrections, which cancel whatever was on inside C.
# 4. The tally is a Counter from cuboid to its net sign, so the same cuboid
#    arising twice with opposite signs cancels out, and the tally stays small.
# 5. For part 1, clip each step to the region first (skipping steps that miss
#    it entirely); then the same counting gives the answer for the region.


def overlap(a, b):
    """The cuboid shared by a and b, or None. Cuboids are (x1, x2, y1, y2, z1, z2), inclusive."""
    lo = [max(a[k], b[k]) for k in (0, 2, 4)]
    hi = [min(a[k], b[k]) for k in (1, 3, 5)]
    if any(l > h for l, h in zip(lo, hi)):
        return None
    return (lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])


def volume(c):
    return (c[1] - c[0] + 1) * (c[3] - c[2] + 1) * (c[5] - c[4] + 1)


def cubes_on(steps):  # steps 2-4
    tally = Counter()
    for on, cuboid in steps:
        corrections = Counter()
        for k, sign in tally.items():
            shared = overlap(cuboid, k)
            if shared:
                corrections[shared] -= sign
        if on:
            corrections[cuboid] += 1
        tally.update(corrections)
        tally = Counter({k: s for k, s in tally.items() if s})  # drop cuboids that cancelled
    return sum(sign * volume(k) for k, sign in tally.items())


REGION = (-50, 50, -50, 50, -50, 50)
clipped = [(on, c) for on, cuboid in steps if (c := overlap(cuboid, REGION))]  # step 5
print("Part 1:", cubes_on(clipped))

# Part 2: the same, without the region.
#
# 6. The counting never looked at single cubes, so nothing changes: run
#    cubes_on on the unclipped steps. The answer runs to quadrillions of
#    cubes, but the tally only holds cuboids, and Python's integers don't
#    overflow.

print("Part 2:", cubes_on(steps))
