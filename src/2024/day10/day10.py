import fileinput

import networkx as nx

grid = {(r, c): int(ch) for r, line in enumerate(fileinput.input("input.txt")) for c, ch in enumerate(line.strip())}

# Part 1: the sum of the trailhead scores: for each 0, how many 9s can be
# reached by paths that climb exactly 1 at every step (up/down/left/right).
#
# 1. Make a directed graph with an edge from each cell to each neighbour
#    exactly one higher. A trail is a path in it from a 0 to a 9.
# 2. A trailhead's score is the number of 9s among its descendants.
#
# Part 2: the sum of the ratings: the number of distinct trails from each
# 0 to any 9.
#
# 3. Count paths with a pass over the heights from 9 down to 0: a 9 has one
#    trail (itself); any other cell has the sum of its uphill neighbours'.

trails = nx.DiGraph()
trails.add_nodes_from(grid)
for (r, c), h in grid.items():
    for q in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if grid.get(q) == h + 1:
            trails.add_edge((r, c), q)

heads = [p for p, h in grid.items() if h == 0]
print("Part 1:", sum(sum(grid[q] == 9 for q in nx.descendants(trails, p)) for p in heads))  # step 2

paths = {}
for p in sorted(grid, key=grid.get, reverse=True):  # step 3: highest first
    paths[p] = 1 if grid[p] == 9 else sum(paths[q] for q in trails.successors(p))
print("Part 2:", sum(paths[p] for p in heads))
