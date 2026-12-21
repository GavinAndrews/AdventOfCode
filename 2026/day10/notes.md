---
algorithms: bfs, a-star, state-space-search, input-structure
puzzle: Regions of a frozen lake hold robots, crystals and shelters, and every robot must reach a shelter. Part 1 multiplies the fewest moves for each region when robots are steered one at a time; part 2 when every instruction is broadcast to all the robots in a region.
---

The input's walls split every region into sealed, tree-shaped pockets, each holding one robot and one shelter.

Part 1: the robots are independent, so the answer is the sum of each robot's BFS distance to its shelter.

Part 2: every instruction moves all the robots at once, so the search is over joint states, the tuple of every robot's tile. Plain BFS is too slow. A* with the heuristic "the furthest robot's distance" is admissible, because one instruction moves each robot at most one step closer, and it finishes quickly.
