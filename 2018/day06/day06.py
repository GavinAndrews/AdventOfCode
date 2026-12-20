import fileinput
from collections import Counter

# Part 1: the size of the largest finite area (cells closer, by Manhattan
# distance, to one point than to any other).
#
# 1. Check every cell of the bounding box of the points. A cell tied between
#    points belongs to none.
# 2. An area touching the box's edge carries on outward for ever (beyond
#    the box, the closest point only changes by drifting further out), so
#    those areas are infinite and don't count.
#
# Part 2: the number of cells whose total distance to all points is below
# 10,000.
#
# 3. Only the box needs checking: stepping outward from the box's edge moves
#    further from every point (they are all inside), so if no edge cell
#    qualifies, no cell outside does either. The assert checks that.

def read_points(path):
    return [tuple(map(int, line.split(","))) for line in fileinput.input(path) if line.strip()]


def solve(points, limit=10_000):
    xs, ys = [x for x, _ in points], [y for _, y in points]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    owner, infinite, region, edge_hits = Counter(), set(), 0, 0
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            dists = [abs(x - px) + abs(y - py) for px, py in points]
            best = min(dists)
            on_edge = x in (x0, x1) or y in (y0, y1)
            if dists.count(best) == 1:
                i = dists.index(best)
                owner[i] += 1
                if on_edge:  # step 2
                    infinite.add(i)
            if sum(dists) < limit:
                region += 1
                edge_hits += on_edge
    assert edge_hits == 0  # step 3
    return max(n for i, n in owner.items() if i not in infinite), region


if __name__ == '__main__':
    assert solve(read_points("test.txt"), 32) == (17, 16)
    part1, part2 = solve(read_points("input.txt"))
    print("Part 1:", part1)
    print("Part 2:", part2)
