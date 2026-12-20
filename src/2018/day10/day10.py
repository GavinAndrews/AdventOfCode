import fileinput
import re

points = [tuple(map(int, re.findall(r"-?\d+", line))) for line in fileinput.input("input.txt") if line.strip()]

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


def at(t):
    return {(x + t * vx, y + t * vy) for x, y, vx, vy in points}


def height(t):
    ys = [y + t * vy for _, y, _, vy in points]
    return max(ys) - min(ys)


t = 0
while height(t + 1) < height(t):  # step 1
    t += 1

sky = at(t)
x0, y0 = min(x for x, _ in sky), min(y for _, y in sky)
width = max(x for x, _ in sky) - x0 + 1
rows = ["".join("#" if (x0 + c, y0 + r) in sky else "." for c in range(width)) for r in range(10)]
print("\n".join(r.replace(".", " ") for r in rows))
letters = "".join(SHAPES.get("/".join(r[i:i + 6] for r in rows), "?") for i in range(0, width, 8))  # step 2
print("Part 1:", letters)
print("Part 2:", t)
