import fileinput

import networkx as nx

grid = {(r, c): ch for r, line in enumerate(fileinput.input("input.txt")) for c, ch in enumerate(line.strip())}
start = next(p for p, ch in grid.items() if ch == "S")
end = next(p for p, ch in grid.items() if ch == "E")
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # east first: the reindeer starts facing east

# Part 1: the lowest score from S to E: 1 per step forward, 1000 per
# quarter turn.
#
# 1. A state is (cell, facing). Edges: step forward (cost 1) into an open
#    cell, or turn left or right on the spot (cost 1000). Every facing at
#    E leads to one finishing node at cost 0. Dijkstra (networkx) gives the
#    best score.
#
# Part 2: how many cells are on at least one best path?
#
# 2. A state lies on a best path exactly when (best cost from the start to
#    it) + (best cost from it to the finish) equals the best score. Get the
#    second set of distances by running Dijkstra backwards from the finish.

maze = nx.DiGraph()
for p, ch in grid.items():
    if ch == "#":
        continue
    for i, (dr, dc) in enumerate(DIRS):
        q = (p[0] + dr, p[1] + dc)
        if grid.get(q, "#") != "#":
            maze.add_edge((p, i), (q, i), weight=1)
        maze.add_edge((p, i), (p, (i + 1) % 4), weight=1000)
        maze.add_edge((p, i), (p, (i - 1) % 4), weight=1000)
for i in range(4):
    maze.add_edge((end, i), "finish", weight=0)

from_start = nx.single_source_dijkstra_path_length(maze, (start, 0))
to_finish = nx.single_source_dijkstra_path_length(maze.reverse(copy=False), "finish")
best = from_start["finish"]
print("Part 1:", best)
print("Part 2:", len({state[0] for state in maze if state != "finish"
                      and from_start.get(state, 1e18) + to_finish.get(state, 1e18) == best}))  # step 2
