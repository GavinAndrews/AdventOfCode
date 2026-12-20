import fileinput

import numpy as np


def to_grid(text):
    return np.array([[ch == "#" for ch in row] for row in text.split("/")], dtype=bool)


def read_rules(path):
    rules = {}
    for line in fileinput.input(path):
        if line.strip():
            src, dst = map(to_grid, line.strip().split(" => "))
            # step 2: every rotation and flip of a pattern uses the same rule
            for g in (src, np.fliplr(src)):
                for k in range(4):
                    rules[np.rot90(g, k).tobytes() + bytes([len(src)])] = dst
    return rules


START = to_grid(".#./..#/###")

# Part 1: how many pixels are on after 5 iterations?
#
# 1. Each iteration splits the grid into 2x2 squares if its size is even,
#    else 3x3, replaces each square with its rule's 3x3 or 4x4 output, and
#    joins them back up.
# 2. A rule matches a square that is any rotation or flip of its pattern,
#    so store all 8 versions of every pattern (keyed by the pattern's bytes
#    and size) and look squares up directly.
#
# Part 2: after 18 iterations (a grid of 2,187 x 2,187: fine with numpy).


def enhance(g, rules):
    n = len(g)
    k = 2 if n % 2 == 0 else 3
    blocks = n // k
    out = [[rules[g[r * k:(r + 1) * k, c * k:(c + 1) * k].tobytes() + bytes([k])] for c in range(blocks)] for r in range(blocks)]
    return np.block(out)


def pixels_on(rules, iterations):
    g = START
    for _ in range(iterations):
        g = enhance(g, rules)
    return int(g.sum())


if __name__ == '__main__':
    assert pixels_on(read_rules("test.txt"), 2) == 12
    rules = read_rules("input.txt")
    print("Part 1:", pixels_on(rules, 5))
    print("Part 2:", pixels_on(rules, 18))
