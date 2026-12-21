from collections import deque

# Part 1: bricks of sand, each a line of cubes, hang in the air. Let them fall
# until they rest. How many could be removed without any other brick falling?
#
# 1. Settle the bricks lowest first. Keep, for every (x, y) column, the height
#    of the top of the pile there and which brick it belongs to. A brick comes
#    to rest one above the highest point under its footprint, and the bricks
#    that reach that height under it are its supports.
# 2. A brick is safe to remove if every brick it holds up has another support
#    as well.
#
# Part 2: for each brick, how many others would fall if it alone were removed?
# Add those up.
#
# 3. Remove the brick and walk upwards through the bricks it holds, in order of
#    height: a brick falls once all of its supports have fallen. Count them.


def read(path):
    bricks = []
    for line in open(path):
        if line.strip():
            a, b = line.strip().split("~")
            bricks.append((tuple(map(int, a.split(","))), tuple(map(int, b.split(",")))))
    return sorted(bricks, key=lambda br: min(br[0][2], br[1][2]))


def settle(bricks):  # step 1
    top = {}  # (x, y) -> (height, brick index)
    below = []  # below[i]: the bricks brick i rests on
    for i, ((x1, y1, z1), (x2, y2, z2)) in enumerate(bricks):
        cells = [(x, y) for x in range(min(x1, x2), max(x1, x2) + 1) for y in range(min(y1, y2), max(y1, y2) + 1)]
        rest = max((top[c][0] for c in cells if c in top), default=0)
        below.append({top[c][1] for c in cells if c in top and top[c][0] == rest})
        height = abs(z2 - z1) + 1
        for c in cells:
            top[c] = (rest + height, i)
    above = [set() for _ in bricks]
    for i, supports in enumerate(below):
        for s in supports:
            above[s].add(i)
    return below, above


def would_fall(i, below, above):  # step 3
    fallen = {i}
    queue = deque(sorted(above[i]))
    while queue:
        j = queue.popleft()
        if j not in fallen and below[j] <= fallen:
            fallen.add(j)
            queue.extend(above[j])
    return len(fallen) - 1


def solve(path):
    below, above = settle(read(path))
    safe = sum(all(len(below[j]) > 1 for j in above[i]) for i in range(len(below)))  # step 2
    return safe, sum(would_fall(i, below, above) for i in range(len(below)))


if __name__ == '__main__':
    assert solve("test.txt") == (5, 7)
    part1, part2 = solve("input.txt")
    print("Part 1:", part1)
    print("Part 2:", part2)
