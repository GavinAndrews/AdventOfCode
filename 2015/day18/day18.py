import fileinput

import numpy as np



def read_grid(name):
    return np.array([[ch == "#" for ch in line.strip()] for line in fileinput.input(name) if line.strip()], dtype=np.uint8)

# Part 1: how many lights are on after 100 steps of a Game of Life?
#
# 1. A light that is on stays on with 2 or 3 neighbours on; a light that is
#    off turns on with exactly 3. Lights off the edge count as off.
# 2. With numpy, pad the grid with a ring of zeros and add up the 8 shifted
#    copies to get every light's neighbour count in one go.
#
# Part 2: the four corner lights are stuck on.
#
# 3. Switch the corners on at the start and again after every step.


def step(g):
    p = np.pad(g, 1)
    h, w = g.shape
    n = sum(p[1 + dr:1 + dr + h, 1 + dc:1 + dc + w] for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)  # step 2
    return ((n == 3) | ((g == 1) & (n == 2))).astype(np.uint8)


def corners_on(g):  # step 3
    g = g.copy()
    g[0, 0] = g[0, -1] = g[-1, 0] = g[-1, -1] = 1
    return g


def run(grid, steps, stuck=False, trace=None):
    g = corners_on(grid) if stuck else grid
    for _ in range(steps):
        g = step(g)
        if stuck:
            g = corners_on(g)
        if trace is not None:
            trace(g)
    return int(g.sum())


if __name__ == '__main__':
    example = read_grid("test.txt")
    assert run(example, 4) == 4 and run(example, 5, stuck=True) == 17
    grid = read_grid("input.txt")
    print("Part 1:", run(grid, 100))
    print("Part 2:", run(grid, 100, stuck=True))
