---
algorithms: networkx, connected-components
puzzle: Each program lists the programs it has two-way pipes to. Part 1 counts the programs in program 0's group; part 2 counts the groups.
---

The pipes work both ways, so they make an undirected graph, and a group is a connected component of it.

- **Part 1:** the size of `nx.node_connected_component(pipes, 0)`: 283 programs, at most 41 pipes from program 0.
- **Part 2:** `nx.number_connected_components(pipes)`: 195 groups among the 2,000 programs, 68 of them a lone program piped only to itself.

The solution used to run at module level. It now has `read_pipes`, `part1` and `part2` functions, and the main checks the puzzle's example (`test.txt`: 6 and 2) first.
