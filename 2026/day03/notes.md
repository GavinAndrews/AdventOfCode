---
algorithms: sets, brute-force
puzzle: A map of trees, any four of which might stand at the corners of a square. The single question counts the squares the map contains, at any angle.
---

The trees go into a set of `(x, y)`. Any pair of trees could be one edge of a square: turn the edge vector 90 degrees each way and look up the two other corners. A square is found once from each of its four edges, so the sorted tuple of corners goes into a set to remove repeats.

Part 1 allows only upright squares, so a sloping edge is skipped. Part 2 counts squares at any angle with the same loop.
