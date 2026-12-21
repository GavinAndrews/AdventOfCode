---
algorithms: simulation, grid, manhattan-geometry
puzzle: Navigation instructions move a ferry north, south, east or west, turn it, or move it forward. Part 2 reads them as moving a waypoint around the ship instead; both want the ship's Manhattan distance from the start.
---

A direct simulation with x and y, where north is `-y`.

- **Part 1:** the instructions move the ferry or turn its heading. Headings are the four unit vectors, and turns go through an angle table.
- **Part 2:** the same letters move a waypoint kept relative to the ship. A rotation by 90 degrees maps `(x, y)` to `(-y, x)`, and `F n` moves the ship `n` times by the waypoint.

The answer is the Manhattan distance from the start.
