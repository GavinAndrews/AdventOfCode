import fileinput
import re



def read_reindeer(name):
    reindeer = []
    for line in fileinput.input(name):
        m = re.match(r"(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds\.", line)
        if m:
            reindeer.append((m[1], int(m[2]), int(m[3]), int(m[4])))
    return reindeer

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


def part1(reindeer, race):
    return max(distance(*r[1:], race) for r in reindeer)


def points_after(reindeer, race):
    points = [0] * len(reindeer)
    for t in range(1, race + 1):  # step 2
        dists = [distance(*r[1:], t) for r in reindeer]
        lead = max(dists)
        for i, d in enumerate(dists):
            points[i] += d == lead
    return points


if __name__ == '__main__':
    example = read_reindeer("test.txt")
    assert part1(example, 1000) == 1120 and points_after(example, 1000) == [312, 689]
    reindeer = read_reindeer("input.txt")
    print("Part 1:", part1(reindeer, 2503))
    print("Part 2:", max(points_after(reindeer, 2503)))
