import fileinput

# Part 1: of 10,000 bursts, how many cause an infection?
#
# 1. The carrier starts in the middle facing up. Each burst: on an infected
#    node turn right, else turn left; flip the node; move forward. Count the
#    bursts that infect. The grid is infinite, so keep only the non-clean
#    nodes in a dict.
#
# Part 2: nodes now go clean -> weakened -> infected -> flagged -> clean,
# and the carrier turns left on clean, keeps going on weakened, turns right
# on infected and reverses on flagged. Bursts: 10,000,000.
#
# 2. Directions are (dr, dc); turning right is (dc, -dr), left (-dc, dr).

TURN = {".": lambda d: (-d[1], d[0]), "W": lambda d: d, "#": lambda d: (d[1], -d[0]), "F": lambda d: (-d[0], -d[1])}


PART1 = {".": "#", "#": "."}
PART2 = {".": "W", "W": "#", "#": "F", "F": "."}


def read_grid(path):
    rows = [line.strip() for line in fileinput.input(path) if line.strip()]
    start = {(r, c): "#" for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    return start, (len(rows) // 2, len(rows[0]) // 2)


def bursts(grid, n, cycle, trace=None):
    start, middle = grid
    nodes, pos, d, infections = dict(start), middle, (-1, 0), 0
    for _ in range(n):
        if trace is not None:
            trace(pos, nodes)
        state = nodes.get(pos, ".")
        d = TURN[state](d)  # step 2
        new = cycle[state]
        if new == ".":
            del nodes[pos]
        else:
            nodes[pos] = new
        infections += new == "#"
        pos = (pos[0] + d[0], pos[1] + d[1])
    return infections


if __name__ == '__main__':
    example = read_grid("test.txt")
    assert bursts(example, 70, PART1) == 41 and bursts(example, 10_000, PART1) == 5587
    assert bursts(example, 100, PART2) == 26
    grid = read_grid("input.txt")
    print("Part 1:", bursts(grid, 10_000, PART1))
    print("Part 2:", bursts(grid, 10_000_000, PART2))
