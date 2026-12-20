import fileinput

# Dots "x,y", a blank line, then instructions "fold along y=7".
dot_block, fold_block = "".join(fileinput.input("input.txt")).strip().split("\n\n")
dots = {tuple(map(int, line.split(","))) for line in dot_block.splitlines()}
folds = []
for line in fold_block.splitlines():
    axis, at = line.removeprefix("fold along ").split("=")
    folds.append((axis, int(at)))

# Part 1: fold once, then count the dots still visible.
#
# 1. Folding along y = k sends the bottom half up: a dot at distance d
#    below the line, y = k + d, lands at the same distance above it,
#    y = k - d. So y becomes 2k - y, and dots above the line stay put.
#    Folding along x = k does the same to x.
# 2. Keep the dots as a set of (x, y). Two dots that land on the same
#    place merge into one automatically, which is exactly "overlapping dots
#    count once".
# 3. The paper never needs to exist as a grid: each fold just maps every
#    dot to its new position (about 900 dots, a dozen folds).


def fold(dots, axis, k):
    if axis == "x":
        return {(2 * k - x if x > k else x, y) for x, y in dots}  # step 1
    return {(x, 2 * k - y if y > k else y) for x, y in dots}


print("Part 1:", len(fold(dots, *folds[0])))  # step 2

# Part 2: do every fold; the dots left spell eight capital letters.
#
# 4. After all the folds, the dots fit in a small rectangle: the last x fold
#    and the last y fold set its width and height. Draw it with # for a dot
#    and a space otherwise, and read the letters off the picture. Each letter
#    is 4 columns wide with a blank column after it, 6 rows high.
#    (The real input reads ZKAUCFUC.)

for axis, k in folds:
    dots = fold(dots, axis, k)

width, height = max(x for x, _ in dots) + 1, max(y for _, y in dots) + 1
print("Part 2:")
for y in range(height):
    print("".join("#" if (x, y) in dots else " " for x in range(width)))  # step 4
