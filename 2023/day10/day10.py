INPUT_FILE = 'input.txt'
#INPUT_FILE = 'test.txt'

# Each pipe joins two of its four sides: | north-south, - east-west, and the
# bends L (north-east), J (north-west), 7 (south-west), F (south-east).
OPEN = {"|": "NS", "-": "EW", "L": "NE", "J": "NW", "7": "SW", "F": "SE"}
STEP = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
BACK = {"N": "S", "S": "N", "E": "W", "W": "E"}

# 1. S hides the pipe under it. It must join exactly the two neighbours that
#    have a pipe opening back towards S, so look at all four and pick the pipe
#    with those two sides. (In every example and input exactly two neighbours
#    point back at S; a third would make S ambiguous.)
#
# 2. Walk the loop. From S, leave by one of its sides. At each tile, the way
#    out is the side that is not the one just come in by. Stop on reaching S
#    again. Every tile has exactly two openings, so this needs no search and
#    nothing is visited twice.
#
# 3. Part 1: the farthest point, going either way round, is half the loop's
#    length.
#
# 4. Part 2: the tiles inside the loop. The loop's tile centres are the
#    corners of a polygon that never crosses itself, so:
#    - the shoelace formula gives its area A, the sum of x_i*y_(i+1) -
#      x_(i+1)*y_i around the loop, halved;
#    - Pick's theorem links that area to the whole-number points:
#      A = I + B/2 - 1, where B is the number of points on the boundary (the
#      loop's tiles) and I the number strictly inside;
#    - so I = A - B/2 + 1, the tiles enclosed. Squeezing between pipes needs
#      no special care, because a tile between two parallel pipes that are
#      both part of the loop is simply not inside the polygon.


def read(fname):
    return [l.rstrip("\n") for l in open(fname) if l.strip()]


def start_pipe(rows):  # step 1
    r, c = next((r, row.index("S")) for r, row in enumerate(rows) if "S" in row)
    sides = ""
    for d in "NSEW":
        dr, dc = STEP[d]
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(rows) and 0 <= nc < len(rows[nr]) and BACK[d] in OPEN.get(rows[nr][nc], ""):
            sides += d
    pipe = next(p for p, o in OPEN.items() if set(o) == set(sides))
    return (r, c), pipe


def loop(rows):  # step 2
    start, pipe = start_pipe(rows)
    tiles, came_in, (r, c) = [start], None, start
    out = OPEN[pipe][0]
    while True:
        dr, dc = STEP[out]
        r, c = r + dr, c + dc
        if (r, c) == start:
            return tiles
        tiles.append((r, c))
        came_in = BACK[out]
        out = OPEN[rows[r][c]].replace(came_in, "")


def part1(rows):
    return len(loop(rows)) // 2  # step 3


def part2(rows):
    tiles = loop(rows)
    twice_area = abs(sum(r1 * c2 - r2 * c1 for (r1, c1), (r2, c2) in zip(tiles, tiles[1:] + tiles[:1])))
    return twice_area // 2 - len(tiles) // 2 + 1  # step 4: Pick's theorem


if __name__ == '__main__':
    assert part1(read('test.txt')) == 4 and part1(read('test2.txt')) == 8
    assert part2(read('test4.txt')) == 4 and part2(read('test5.txt')) == 8 and part2(read('test6.txt')) == 10

    rows = read(INPUT_FILE)
    print(f"Part 1: {part1(rows)}")
    print(f"Part 2: {part2(rows)}")
