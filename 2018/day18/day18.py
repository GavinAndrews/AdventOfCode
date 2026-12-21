import fileinput

# Part 1: a 50 x 50 area of open ground (.), trees (|) and lumberyards (#)
# changes every minute, each acre by its eight neighbours:
#   open ground grows trees if 3 or more neighbours are trees;
#   trees become a lumberyard if 3 or more neighbours are lumberyards;
#   a lumberyard stays only if it has a lumberyard and trees beside it,
#   otherwise it becomes open ground.
# After 10 minutes, what is trees x lumberyards?
#
# 1. Keep the area as a dict from (x, y) to its character. Each minute builds
#    a new dict from the old one, so no acre sees a half-updated neighbour.
#
# Part 2: the same after 1,000,000,000 minutes.
#
# 2. The area soon settles into a loop. Remember every whole area seen (as
#    one string) with the minute it appeared. When one comes round again, the
#    loop length is the gap, and minute 1,000,000,000 shows the same area as
#    the minute in the loop that is the same distance from its start.

AROUND = [(dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy]


def make_grid(lines):
    lines = [line.strip() for line in lines if line.strip()]
    grid = {(x, y): c for y, line in enumerate(lines) for x, c in enumerate(line)}
    return len(lines[0]), len(lines), grid


def step(w, h, grid):  # step 1
    new = {}
    for (x, y), c in grid.items():
        near = [grid.get((x + dx, y + dy)) for dx, dy in AROUND]
        trees, yards = near.count("|"), near.count("#")
        if c == ".":
            new[x, y] = "|" if trees >= 3 else "."
        elif c == "|":
            new[x, y] = "#" if yards >= 3 else "|"
        else:
            new[x, y] = "#" if yards and trees else "."
    return new


def value(grid):
    chars = list(grid.values())
    return chars.count("|") * chars.count("#")


def after(lines, minutes):
    w, h, grid = make_grid(lines)
    seen, history = {}, []
    for minute in range(minutes + 1):
        key = "".join(grid[x, y] for y in range(h) for x in range(w))
        if key in seen:  # step 2
            start = seen[key]
            return value(history[start + (minutes - start) % (minute - start)])
        seen[key] = minute
        history.append(grid)
        if minute < minutes:
            grid = step(w, h, grid)
    return value(grid)


def part1(lines):
    return after(lines, 10)


def part2(lines):
    return after(lines, 1_000_000_000)


if __name__ == '__main__':
    assert part1(list(open("test.txt"))) == 1147
    lines = list(fileinput.input(files="input.txt"))
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
