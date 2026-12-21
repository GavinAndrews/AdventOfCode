---
algorithms: bfs, grid, simulation
puzzle: A beam of light crosses a grid of mirrors and splitters. Part 1 counts the energised tiles for a beam entering at the top left; part 2 finds the best entry point on any edge.
---

Trace the beam with a queue of `(position, direction)` states. Mirrors turn it, and splitters fork it into two. A set of seen states stops loops. Part 2 tries every edge cell as the entry point and keeps the most energised.
