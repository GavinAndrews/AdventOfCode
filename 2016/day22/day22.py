import fileinput
import re

import networkx as nx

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

def read_nodes(path):
    nodes = {}
    for line in fileinput.input(path):
        m = re.match(r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T", line)
        if m:
            x, y, size, used, avail = map(int, m.groups())
            nodes[x, y] = (size, used, avail)
    return nodes


def part1(nodes):
    return sum(1 for a, (_, used, _) in nodes.items() if used
               for b, (_, _, avail) in nodes.items() if a != b and used <= avail)


def walls_of(nodes):
    smallest = min(size for size, _, _ in nodes.values())
    return {p for p, (_, used, _) in nodes.items() if used > smallest}  # step 2: data that fits nowhere


def part2(nodes):
    """(fewest moves, the empty node's path to beside the goal)."""
    empty = next(p for p, (_, used, _) in nodes.items() if used == 0)
    walls = walls_of(nodes)
    x_max = max(x for x, _ in nodes)
    assert sum(used == 0 for _, used, _ in nodes.values()) == 1
    assert not any(y <= 1 for _, y in walls)  # step 4
    grid = nx.grid_2d_graph(x_max + 1, max(y for _, y in nodes) + 1)
    grid.remove_nodes_from(walls)
    goal = (x_max, 0)
    grid_without_goal = grid.subgraph(set(grid) - {goal})
    path = nx.shortest_path(grid_without_goal, empty, (x_max - 1, 0))  # step 3
    return len(path) - 1 + 1 + 5 * (x_max - 1), path


if __name__ == '__main__':
    assert part2(read_nodes("test.txt"))[0] == 7
    nodes = read_nodes("input.txt")
    print("Part 1:", part1(nodes))
    print("Part 2:", part2(nodes)[0])
