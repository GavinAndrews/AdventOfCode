---
algorithms: dijkstra, networkx, grid
puzzle: A grid of risk levels; moving into a square costs its risk. Part 1 wants the lowest total risk from the top left to the bottom right; part 2 tiles the map five times each way, with risks rising.
---

The risk of entering a cell is the weight of each edge into it, in a networkx directed grid graph, and `dijkstra_path_length` gives the lowest total risk. Part 2 tiles the map 5 by 5 with the risks raised and wrapped from 9 back to 1.
