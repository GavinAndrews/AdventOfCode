---
algorithms: bfs, grid, simulation
---

Trace the beam with a queue of `(position, direction)` states. Mirrors turn it, and splitters fork it into two. A set of seen states stops loops. Part 2 tries every edge cell as the entry point and keeps the most energised.
