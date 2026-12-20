import fileinput
import re

# Part 1: the message the points spell out.
#
# 1. Each point moves in a straight line, so at time t it is at
#    position + t * velocity. The message appears when the points are
#    closest together: find the t where their height (max y - min y) is
#    smallest. The height shrinks until then and grows after, so walk t
#    forward until it starts growing again.
# 2. Print the picture, and read it with a table of the letter shapes
#    (6 wide, 10 tall, 2 columns apart). The table only holds the letters
#    this input uses; any other shape reads as "?".
#
# Part 2: how many seconds that took: the t from step 1.

FONT = {
    "A": "..##../.#..#./#....#/#....#/#....#/######/#....#/#....#/#....#/#....#",
    "E": "######/#...../#...../#...../#####./#...../#...../#...../#...../######",
    "H": "#....#/#....#/#....#/#....#/######/#....#/#....#/#....#/#....#/#....#",
    "J": "...###/....#./....#./....#./....#./....#./....#./#...#./#...#./.###..",
    "K": "#....#/#...#./#..#../#.#.../##..../##..../#.#.../#..#../#...#./#....#",
    "N": "#....#/##...#/##...#/#.#..#/#.#..#/#..#.#/#..#.#/#...##/#...##/#....#",
    "X": "#....#/#....#/.#..#./.#..#./..##../..##../.#..#./.#..#./#....#/#....#",
    "Z": "######/.....#/.....#/....#./...#../..#.../.#..../#...../#...../######",
}
SHAPES = {v: k for k, v in FONT.items()}


def read_points(path):
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in fileinput.input(path) if line.strip()]


def at(points, t):
    return {(x + t * vx, y + t * vy) for x, y, vx, vy in points}


def height(points, t):
    ys = [y + t * vy for _, y, _, vy in points]
    return max(ys) - min(ys)


def settle(points):
    t = 0
    while height(points, t + 1) < height(points, t):  # step 1
        t += 1
    return t


def picture(points, t):
    sky = at(points, t)
    x0, y0 = min(x for x, _ in sky), min(y for _, y in sky)
    width = max(x for x, _ in sky) - x0 + 1
    return ["".join("#" if (x0 + c, y0 + r) in sky else "." for c in range(width)) for r in range(height(points, t) + 1)]


def read_letters(rows):
    return "".join(SHAPES.get("/".join(r[i:i + 6] for r in rows), "?") for i in range(0, len(rows[0]), 8))  # step 2


if __name__ == '__main__':
    example = read_points("test.txt")
    assert settle(example) == 3 and len(picture(example, 3)) == 8  # the example spells HI, 8 rows tall
    points = read_points("input.txt")
    t = settle(points)
    rows = picture(points, t)
    print("\n".join(r.replace(".", " ") for r in rows))
    print("Part 1:", read_letters(rows))
    print("Part 2:", t)
