import fileinput
from itertools import combinations

red = [tuple(map(int, line.split(","))) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: any two red tiles can be opposite corners of a rectangle. Find the
# largest area.
#
# 1. Area counts tiles, and both corner tiles are inside the rectangle, so a
#    side from x1 to x2 is |x1 - x2| + 1 tiles long, not |x1 - x2|. Check on
#    the example: 2,5 to 11,1 is (9 + 1) * (4 + 1) = 50, and 7,3 to 2,3 is
#    (5 + 1) * (0 + 1) = 6, a one-tile-thick strip that still has area.
# 2. Other red tiles inside the rectangle don't matter; nothing in part 1
#    forbids them.
# 3. So just try every pair. About 500 tiles is about 125,000 pairs, which
#    is instant; there is no need for anything clever like only checking the
#    convex hull.


def area(a, b):
    (x1, y1), (x2, y2) = a, b
    return (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)  # step 1


print("Part 1:", max(area(a, b) for a, b in combinations(red, 2)))  # step 3

# Part 2: the red tiles, in list order, are the corners of a closed loop
# joined by straight lines of green tiles, and everything inside the loop is
# green too. The rectangle may now only cover red or green tiles, so it has
# to lie entirely inside the loop.
#
# 1. The obvious way, drawing the floor tile by tile, fails: coordinates go
#    up to about 100,000, so the floor is about 10^10 tiles.
# 2. Coordinate compression. Only about 250 distinct x values (and 250 y
#    values) are corners. Between two neighbouring ones nothing changes, so a
#    whole band of columns can be treated as one "cell". For each corner x,
#    keep both x and x + 1 as cut points: then column x is a cell of its own,
#    one tile wide, and the band from x + 1 up to the next corner is another.
#    That gives about 500 x 500 = 250,000 cells, each either wholly inside
#    the loop or wholly outside it.
# 3. Keeping x + 1 matters. Cutting only at x would put a loop edge and the
#    tiles just past it in the same cell. It also handles two edges on
#    neighbouring columns, with outside floor between them that no tile
#    centre is in: tile-sized cells see it exactly as the puzzle does.
# 4. Mark the loop itself: each edge between consecutive red tiles covers a
#    straight run of cells.
# 5. Flood fill the outside, starting from a padding cell beyond the
#    smallest coordinate and stepping between cells that aren't on the loop.
#    Whatever the flood can't reach is the loop or its inside, i.e. red or
#    green.
# 6. A rectangle is allowed when it contains no outside cell. Counting
#    outside cells in a rectangle is O(1) with a 2D prefix sum:
#    P[i][j] = outside cells in rows < i and columns < j, and the count in
#    rows i1..i2, columns j1..j2 is
#    P[i2+1][j2+1] - P[i1][j2+1] - P[i2+1][j1] + P[i1][j1].
# 7. Try every pair again, as in part 1, and keep the largest allowed area.
#    Checking the biggest rectangles first lets us stop at the first allowed
#    one.


def cuts(values):
    # Step 2: cut points, with padding before and after so the outside is
    # one connected region around the loop.
    return sorted({v for c in values for v in (c, c + 1)} | {min(values) - 1, max(values) + 2})


xs, ys = cuts([x for x, _ in red]), cuts([y for _, y in red])
col = {x: i for i, x in enumerate(xs)}
row = {y: i for i, y in enumerate(ys)}
W, H = len(xs) - 1, len(ys) - 1  # cell (i, j) covers rows ys[i]..ys[i+1]-1, columns xs[j]..xs[j+1]-1

loop = [[False] * W for _ in range(H)]
for (x1, y1), (x2, y2) in zip(red, red[1:] + red[:1]):  # step 4
    for i in range(min(row[y1], row[y2]), max(row[y1], row[y2]) + 1):
        for j in range(min(col[x1], col[x2]), max(col[x1], col[x2]) + 1):
            loop[i][j] = True

outside = [[False] * W for _ in range(H)]
outside[0][0] = True
stack = [(0, 0)]
while stack:  # step 5
    i, j = stack.pop()
    for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
        if 0 <= ni < H and 0 <= nj < W and not loop[ni][nj] and not outside[ni][nj]:
            outside[ni][nj] = True
            stack.append((ni, nj))

P = [[0] * (W + 1) for _ in range(H + 1)]
for i in range(H):  # step 6
    for j in range(W):
        P[i + 1][j + 1] = outside[i][j] + P[i][j + 1] + P[i + 1][j] - P[i][j]


def allowed(a, b):
    (x1, y1), (x2, y2) = a, b
    i1, i2 = sorted((row[y1], row[y2]))
    j1, j2 = sorted((col[x1], col[x2]))
    return P[i2 + 1][j2 + 1] - P[i1][j2 + 1] - P[i2 + 1][j1] + P[i1][j1] == 0


pairs = sorted(combinations(red, 2), key=lambda p: area(*p), reverse=True)
print("Part 2:", next(area(a, b) for a, b in pairs if allowed(a, b)))  # step 7
