import fileinput
from collections import Counter
from itertools import combinations
from math import prod

lines = [line.rstrip("\n") for line in fileinput.input(files="input.txt")]

height = len(lines)
width = len(lines[0])

# Set of (x, y) for every '#'; (0, 0) is top left, x goes right, y goes down
trees = {(x, y) for y, line in enumerate(lines) for x, ch in enumerate(line) if ch == "#"}


def is_tree(x, y):
    return (x, y) in trees


def count_squares(upright_only=False):
    """Count squares with a tree in each corner: upright and tilted at any angle,
    or only upright ones if upright_only is True."""
    squares = set()
    # Every pair of trees is a possible edge
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx, dy = x2 - x1, y2 - y1
        if upright_only and dx != 0 and dy != 0:
            continue  # sloping edge, so this can't be an upright square
        # Turn the edge 90 degrees each way to get the other two corners
        for px, py in ((-dy, dx), (dy, -dx)):
            if is_tree(x1 + px, y1 + py) and is_tree(x2 + px, y2 + py):
                corners = ((x1, y1), (x2, y2), (x1 + px, y1 + py), (x2 + px, y2 + py))
                # Each square is found once per edge (4 times), so the set de-duplicates
                squares.add(tuple(sorted(corners)))
    return len(squares)


print(count_squares(upright_only=True))
print(count_squares())
