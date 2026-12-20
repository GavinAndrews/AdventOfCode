---
algorithms: sets, brute-force
---

The trees go into a set of `(x, y)`. Any pair of trees could be one edge of a square: turn the edge vector 90 degrees each way and look up the two other corners. A square is found once from each of its four edges, so the sorted tuple of corners goes into a set to remove repeats.

Part 1 allows only upright squares, so a sloping edge is skipped. Part 2 counts squares at any angle with the same loop.
