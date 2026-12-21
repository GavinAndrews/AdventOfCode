import fileinput

# How many constellations do the fixed points form? Two points join the same
# constellation when they are within Manhattan distance 3 of each other, and
# constellations chain: a point near any member belongs.
#
# 1. Read the four-dimensional points.
# 2. Two points are linked when |dx|+|dy|+|dz|+|dt| <= 3.
# 3. A constellation is a connected group of linked points. Take any point not
#    yet placed, and gather everything reachable from it through links (a
#    breadth-first search over the points); that is one constellation. Repeat
#    until every point is placed. The answer is the number of groups.


def read_points(path):
    return [tuple(int(v) for v in line.split(",")) for line in fileinput.input(path) if line.strip()]  # step 1


def linked(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) <= 3  # step 2


def constellations(points):
    """The groups of points, each a list, in the order they were found."""
    unplaced = set(range(len(points)))
    groups = []
    while unplaced:  # step 3
        start = min(unplaced)
        unplaced.remove(start)
        group, frontier = [start], [start]
        while frontier:
            near = [j for j in unplaced for i in frontier if linked(points[i], points[j])]
            near = sorted(set(near))
            unplaced.difference_update(near)
            group += near
            frontier = near
        groups.append(group)
    return groups


if __name__ == '__main__':
    for name, expected in [("test.txt", 2), ("test2.txt", 4), ("test3.txt", 3), ("test4.txt", 8)]:
        assert len(constellations(read_points(name))) == expected, name
    print("Part 1:", len(constellations(read_points("input.txt"))))
