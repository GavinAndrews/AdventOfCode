---
algorithms: networkx, grid
---

Rolls of paper are nodes, joined when they touch, diagonals included. Part 1 counts the rolls with fewer than four neighbours: their degree.

Part 2 keeps removing accessible rolls until none are left. What survives is exactly the graph's 4-core, which `nx.k_core` gives directly, so the answer is the total minus the core.
