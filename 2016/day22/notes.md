---
algorithms: grid, bfs, networkx, input-structure, closed-form
puzzle: A grid of storage nodes, each with a size and an amount used; data moves only whole, to a neighbour with room for it. Part 1 counts the viable pairs of nodes; part 2 wants the fewest moves to bring the top-right node's data to the top left.
---

- **Part 1:** a straight double loop over the 961 nodes counts pairs where A's data fits in B's free space: 934. Every one of them has the single empty node as B: no other node has room for any node's data.
- **Part 2:** that is what makes it a sliding puzzle. As in the puzzle's example, there is exactly one empty node. A row of huge nodes holds data that fits nowhere, so they are walls, and every other node can only swap with the empty node. A move is just the empty node stepping one square. The solution finds the empty node's shortest path round the wall, to just left of the goal data (a networkx grid graph minus the walls and the goal): 61 steps. One move swaps the data into it. Each further step left costs 5 moves (down, left, left, up round the data, then a swap), and the data needs 29 of them: 61 + 1 + 5 × 29 = 207.

The asserts check what the shortcut relies on: one empty node, and no walls in the top two rows, so the empty node can always go round the data.

The solution used to run at module level. It now has `read_nodes`, `part1`, `walls_of` and `part2` functions, with `part2` also returning the empty node's path for the page. The main checks the puzzle's example (`test.txt`: 7 moves) first.
