---
algorithms: bfs, a-star, state-space-search, input-structure
---

The input's walls split every region into sealed, tree-shaped pockets, each holding one robot and one shelter.

Part 1: the robots are independent, so the answer is the sum of each robot's BFS distance to its shelter.

Part 2: every instruction moves all the robots at once, so the search is over joint states, the tuple of every robot's tile. Plain BFS is too slow. A* with the heuristic "the furthest robot's distance" is admissible, because one instruction moves each robot at most one step closer, and it finishes quickly.
