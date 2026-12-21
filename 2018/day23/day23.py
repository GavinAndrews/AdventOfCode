import fileinput
import heapq
import re

# Part 1: how many nanobots are in range of the one with the largest radius?
# Part 2: of the points in range of the most nanobots, the one nearest the
# origin; the answer is its Manhattan distance from the origin.
#
# 1. Each line is a nanobot: x, y, z and a radius r. A point is in range when
#    its Manhattan distance to the bot is at most r.
# 2. Part 1 is a direct count.
# 3. Part 2 cannot try every point: the coordinates run to hundreds of
#    millions. Search boxes instead. Start with one cube, a power of two on
#    each side, holding every bot. For any box, count the bots that reach some
#    point in it: a bot reaches a box when its distance to the box's nearest
#    point is at most r (clamp the bot's position into the box on each axis).
#    That count is an upper bound for every point inside.
# 4. Keep boxes in a heap ordered by most bots first, then nearest the origin
#    (the distance from the origin to the box's nearest point), then smallest.
#    Pop the best box and split it into eight halves; push those. The first
#    single point to come off the heap is the answer. Its count is exact, and
#    nothing left in the heap could beat it: every other box's count is an
#    upper bound no larger, and on a tie its distance is a lower bound no
#    smaller.


def read_bots(path):
    return [tuple(int(v) for v in re.findall(r"-?\d+", line)) for line in fileinput.input(path) if line.strip()]  # step 1


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def part1(bots):
    strongest = max(bots, key=lambda b: b[3])  # step 2
    return sum(dist(b, strongest) <= strongest[3] for b in bots)


def box_distance(point, low, size):
    """Manhattan distance from point to the nearest point of the cube [low, low + size - 1]."""
    return sum(max(lo - p, 0, p - (lo + size - 1)) for p, lo in zip(point, low))


def reach(bots, low, size):
    return sum(box_distance(b[:3], low, size) <= b[3] for b in bots)  # step 3


def best_point(bots, steps=None):
    """The point in range of the most bots, nearest the origin, and how many bots reach it.
    If steps is a list, each box popped is appended to it: (low, size, count)."""
    lo = [min(b[i] - b[3] for b in bots) for i in range(3)]
    hi = max(max(b[i] + b[3] for b in bots) - lo[i] for i in range(3))
    size = 1
    while size <= hi:
        size *= 2
    heap = [(-len(bots), box_distance((0, 0, 0), lo, size), size, tuple(lo))]
    while heap:  # step 4
        neg, d, size, low = heapq.heappop(heap)
        if steps is not None:
            steps.append((low, size, -neg))
        if size == 1:
            return low, -neg, d
        half = size // 2
        for dx in (0, half):
            for dy in (0, half):
                for dz in (0, half):
                    child = (low[0] + dx, low[1] + dy, low[2] + dz)
                    heapq.heappush(heap, (-reach(bots, child, half), box_distance((0, 0, 0), child, half), half, child))


if __name__ == '__main__':
    assert part1(read_bots("test.txt")) == 7
    assert best_point(read_bots("test2.txt")) == ((12, 12, 12), 5, 36)
    bots = read_bots("input.txt")
    print("Part 1:", part1(bots))
    print("Part 2:", best_point(bots)[2])
