import fileinput
import re

import networkx as nx

nodes = {}
for line in fileinput.input("input.txt"):
    m = re.match(r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T", line)
    if m:
        x, y, size, used, avail = map(int, m.groups())
        nodes[x, y] = (size, used, avail)

# Part 1: the number of viable pairs: A not empty, A != B, and A's data
# fits in B's free space.
#
# 1. A straight double loop over the ~1,000 nodes (a million pairs).
#
# Part 2: the fewest moves to bring the data in the top-right node to the
# top-left node, (0, 0).
#
# 2. As in the puzzle's example, the grid has exactly one empty node, a few
#    "huge" nodes whose data can't move anywhere (walls), and the rest can
#    only ever swap data with the empty node. So a move is really walking
#    the empty node one step, and the walls are the huge nodes.
# 3. First walk the empty node to the spot just left of the goal data
#    (networkx shortest path through the non-wall nodes), then one move
#    swaps it with the goal data, which is now one step further left.
# 4. Each further step left for the data costs 5 moves: the empty node goes
#    round it (down, left, left, up) and swaps (1). The data starts at x_max
#    and must reach x = 0, so after the first swap it needs x_max - 1 more
#    such steps. The asserts check the top two rows are free of walls, so
#    the empty node really can go round.

print("Part 1:", sum(1 for a, (_, used, _) in nodes.items() if used
                     for b, (_, _, avail) in nodes.items() if a != b and used <= avail))

empty = next(p for p, (_, used, _) in nodes.items() if used == 0)
smallest = min(size for size, _, _ in nodes.values())
walls = {p for p, (_, used, _) in nodes.items() if used > smallest}  # step 2: data that fits nowhere
x_max = max(x for x, _ in nodes)
assert sum(used == 0 for _, used, _ in nodes.values()) == 1
assert not any(y <= 1 for _, y in walls)  # step 4
grid = nx.grid_2d_graph(x_max + 1, max(y for _, y in nodes) + 1)
grid.remove_nodes_from(walls)
goal = (x_max, 0)
grid_without_goal = grid.subgraph(set(grid) - {goal})
to_beside_goal = nx.shortest_path_length(grid_without_goal, empty, (x_max - 1, 0))  # step 3
print("Part 2:", to_beside_goal + 1 + 5 * (x_max - 1))
