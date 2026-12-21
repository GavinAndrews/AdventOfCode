---
algorithms: networkx, grid
puzzle: Rolls of paper fill a grid, and a forklift can reach a roll with fewer than four rolls around it. Part 1 counts those; part 2 keeps removing reachable rolls and counts them all.
---

Rolls of paper are nodes, joined when they touch, diagonals included. Part 1 counts the rolls with fewer than four neighbours: their degree.

Part 2 keeps removing accessible rolls until none are left. What survives is exactly the graph's 4-core, which `nx.k_core` gives directly, so the answer is the total minus the core.
