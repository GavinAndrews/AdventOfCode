import fileinput
from collections import Counter
from itertools import combinations, permutations, product

scanners = []
for line in fileinput.input("input.txt"):
    line = line.strip()
    if line.startswith("---"):
        scanners.append([])
    elif line:
        scanners[-1].append(tuple(map(int, line.split(","))))

# Part 1: put every scanner's beacons into scanner 0's frame and count the
# distinct beacons.
#
# 1. The 24 orientations. Each is a way of turning the axes: pick which axis
#    becomes x, y and z (a permutation, 6 ways) and a sign for each (8
#    ways). That gives 48, but half of them are mirror images, which no
#    rotation can make. A turn keeps "handedness"; a mirror flips it. The
#    determinant of a permutation-with-signs is the permutation's parity
#    (+1 even, -1 odd) times the product of the signs, and rotations are
#    exactly the ones where that is +1. That leaves 24.
# 2. A fingerprint that ignores orientation and position: the squared
#    distance between each pair of beacons a scanner sees. Turning or
#    moving the scanner doesn't change these. If two scanners share 12
#    beacons, they share at least 12 * 11 / 2 = 66 of these distances. So
#    only pairs of scanners with 66 or more distances in common are worth
#    trying; the rest are skipped without the 24-orientation search.
# 3. Matching a new scanner against one already placed: for each rotation,
#    every pairing of a placed beacon p with a rotated new beacon q votes
#    for the offset p - q (where the new scanner would sit). If at least 12
#    pairings agree on one offset, that is the rotation and the scanner's
#    position: 12 beacons line up exactly.
# 4. Placing all of them: start from scanner 0 (its frame is the answer's
#    frame) and keep matching unplaced scanners against placed ones, a
#    breadth-first search over the overlaps. Once a scanner is placed, its
#    beacons are stored already turned and moved into scanner 0's frame,
#    so it can serve as a reference for the next ones directly.
# 5. The answer is the size of the set of all placed beacons; shared beacons
#    land on exactly the same point, so the set merges them.
#    (numpy would make step 3's vote a matrix difference, but at 30
#    scanners of ~26 beacons the plain version is fast enough.)


def parity(p):
    """+1 for an even permutation of (0, 1, 2), -1 for an odd one."""
    inversions = sum(p[i] > p[j] for i, j in combinations(range(3), 2))
    return -1 if inversions % 2 else 1


ROTATIONS = [(p, s) for p in permutations(range(3)) for s in product((1, -1), repeat=3)
             if parity(p) * s[0] * s[1] * s[2] == 1]  # step 1
assert len(ROTATIONS) == 24


def rotate(point, rotation):
    p, s = rotation
    return tuple(s[k] * point[p[k]] for k in range(3))


def fingerprint(beacons):  # step 2
    return Counter(sum((a - b) ** 2 for a, b in zip(u, v)) for u, v in combinations(beacons, 2))


def match(placed, beacons):  # step 3
    """Return (rotated and moved beacons, scanner position), or None if they don't overlap."""
    for rotation in ROTATIONS:
        turned = [rotate(b, rotation) for b in beacons]
        votes = Counter(tuple(p[k] - q[k] for k in range(3)) for p in placed for q in turned)
        offset, count = votes.most_common(1)[0]
        if count >= 12:
            return [tuple(q[k] + offset[k] for k in range(3)) for q in turned], offset
    return None


def assemble(scanners):  # step 4
    prints = [fingerprint(s) for s in scanners]
    placed = {0: scanners[0]}
    positions = {0: (0, 0, 0)}
    queue, tried = [0], set()
    while queue:
        ref = queue.pop(0)
        for i in range(len(scanners)):
            if i in placed or (ref, i) in tried:
                continue
            tried.add((ref, i))
            if sum((prints[ref] & prints[i]).values()) < 66:  # step 2's filter
                continue
            found = match(placed[ref], scanners[i])
            if found:
                placed[i], positions[i] = found
                queue.append(i)
    assert len(placed) == len(scanners), "some scanners never matched"
    return placed, positions


placed, positions = assemble(scanners)
beacons = {b for bs in placed.values() for b in bs}  # step 5
print("Part 1:", len(beacons))

# Part 2: the largest Manhattan distance between two scanners.
#
# 6. Step 3 already found every scanner's position in scanner 0's frame
#    (the offset that won the vote is where the scanner sits). So this is
#    just the largest |dx| + |dy| + |dz| over all pairs of positions:
#    30 scanners make 435 pairs.

print("Part 2:", max(sum(abs(a - b) for a, b in zip(u, v)) for u, v in combinations(positions.values(), 2)))
