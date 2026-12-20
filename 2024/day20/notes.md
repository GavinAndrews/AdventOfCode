---
algorithms: bfs, manhattan-geometry, input-structure
---

The racetrack is a single path with no branches (an assert checks), so walk it once and number its cells in order.

A cheat jumps from track cell `i` to a later cell `j`, through walls, in Manhattan distance `d`. It saves `(j - i) - d`.

- Part 1 allows `d <= 2`.
- Part 2 allows `d <= 20`.

Both count the pairs that save at least 100.
