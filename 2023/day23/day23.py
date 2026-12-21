# Part 1: a map of forest paths (.), trees (#) and steep slopes (^ > v <) that
# can only be walked downhill. What is the longest hike from the gap in the top
# row to the gap in the bottom row that never visits a square twice?
#
# 1. The paths are corridors one square wide that meet only at a few
#    junctions. Make the junctions (plus start and end) the nodes of a small
#    graph, and walk each corridor once to find the junction it leads to and
#    its length. In part 1 a corridor can only be walked in the direction its
#    slopes allow.
# 2. Then try every route through that graph depth first, never revisiting a
#    junction, and keep the longest. Visited junctions are bits in an integer.
# 3. The end has only one neighbouring junction, and reaching that junction
#    means going straight to the end (anything else would trap the hike), so
#    the search stops there.
#
# Part 2: the slopes are ordinary paths. What is the longest hike now?

STEPS = {"^": (0, -1), "v": (0, 1), "<": (-1, 0), ">": (1, 0)}


def read(path):
    return [line.rstrip("\n") for line in open(path) if line.strip()]


def graph(grid, slopes):  # step 1
    h, w = len(grid), len(grid[0])
    start, end = (grid[0].index("."), 0), (grid[-1].index("."), h - 1)

    def open_(x, y):
        return 0 <= x < w and 0 <= y < h and grid[y][x] != "#"

    def exits(x, y):
        c = grid[y][x]
        moves = [STEPS[c]] if slopes and c in STEPS else STEPS.values()
        return [(x + dx, y + dy) for dx, dy in moves if open_(x + dx, y + dy)]

    nodes = {start, end} | {(x, y) for y in range(h) for x in range(w)
                            if grid[y][x] != "#" and sum(open_(x + dx, y + dy) for dx, dy in STEPS.values()) > 2}
    edges = {n: {} for n in nodes}
    for n in nodes:
        for first in exits(*n):
            prev, here, length = n, first, 1
            while here not in nodes:
                ahead = [p for p in exits(*here) if p != prev]
                if not ahead:
                    break
                prev, here, length = here, ahead[0], length + 1
            else:
                edges[n][here] = max(edges[n].get(here, 0), length)
    return start, end, edges


def longest(grid, slopes):
    start, end, edges = graph(grid, slopes)
    index = {n: i for i, n in enumerate(edges)}
    into_end = [n for n in edges if end in edges[n]]
    last = into_end[0] if len(into_end) == 1 else None
    best = 0

    def walk(node, seen, length):  # step 2
        nonlocal best
        if node == end or node == last:  # step 3
            best = max(best, length + (edges[node][end] if node == last else 0))
            return
        for nxt, d in edges[node].items():
            bit = 1 << index[nxt]
            if not seen & bit:
                walk(nxt, seen | bit, length + d)

    walk(start, 1 << index[start], 0)
    return best


def solve(path):
    grid = read(path)
    return longest(grid, True), longest(grid, False)


if __name__ == '__main__':
    assert solve("test.txt") == (94, 154)
    part1, part2 = solve("input.txt")
    print("Part 1:", part1)
    print("Part 2:", part2)
