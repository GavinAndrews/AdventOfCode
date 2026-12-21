---
algorithms: bfs, manhattan-geometry, input-structure
puzzle: A racetrack with a single path, where a program may cheat by passing through walls once. Part 1 counts cheats of up to 2 picoseconds that save at least 100; part 2 cheats of up to 20.
---

The racetrack is a single path with no branches (an assert checks), so walk it once and number its cells in order.

A cheat jumps from track cell `i` to a later cell `j`, through walls, in Manhattan distance `d`. It saves `(j - i) - d`.

- Part 1 allows `d <= 2`.
- Part 2 allows `d <= 20`.

Both count the pairs that save at least 100.
