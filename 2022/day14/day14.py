INPUT_FILE = 'input.txt'
#INPUT_FILE = 'test.txt'

SOURCE = (500, 0)

# 1. The rock paths are straight horizontal or vertical runs between the listed
#    points. Mark every square on them in a set of (x, y); y grows downwards.
#
# Part 1: grains fall from (500, 0): down if that square is free, else
#    down-left, else down-right; when none is free the grain rests there.
#    Stop when a grain falls below the lowest rock, since it falls for ever.
# 2. Grains need not start from the top. Each grain follows the path of the
#    grain before it as far as the square that grain filled, since nothing
#    else on that path has changed. So keep the path as a stack: a new grain
#    starts from the top of it, and when a grain comes to rest it is popped.
#    Every square is then pushed and popped about once, rather than each grain
#    falling the whole height.
#
# Part 2: there is a floor at lowest rock + 2, and the sand piles up until it
#    blocks the source. The pile then fills every square that sand can reach,
#    so count those row by row rather than drop grains one at a time.
# 3. Row 0 holds just the source. A square in the next row can be reached if
#    it is not rock and one of the three squares above it (up-left, up,
#    up-right) was reached. Row floor - 1 is the last row sand can stand on.
#    Any reachable square does fill, because sand lands on everything below it
#    first. The answer is the total of the reachable squares.


def read(fname):
    rock = set()
    for line in open(fname):
        if not line.strip():
            continue
        pts = [tuple(map(int, p.split(","))) for p in line.strip().split(" -> ")]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):  # step 1
            for x in range(min(x1, x2), max(x1, x2) + 1):
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    rock.add((x, y))
    return rock


def part1(rock):
    lowest = max(y for _, y in rock)
    filled = set(rock)
    path = [SOURCE]  # step 2
    grains = 0
    while True:
        x, y = path[-1]
        if y > lowest:
            return grains
        for nx in (x, x - 1, x + 1):
            if (nx, y + 1) not in filled:
                path.append((nx, y + 1))
                break
        else:
            filled.add(path.pop())
            grains += 1


def part2(rock):
    floor = max(y for _, y in rock) + 2
    row, total = {SOURCE[0]}, 1  # step 3
    for y in range(1, floor):
        row = {nx for x in row for nx in (x - 1, x, x + 1) if (nx, y) not in rock}
        total += len(row)
    return total


if __name__ == '__main__':
    example = read('test.txt')
    assert part1(example) == 24 and part2(example) == 93

    rock = read(INPUT_FILE)
    print(f"Part 1: {part1(rock)}")
    print(f"Part 2: {part2(rock)}")
