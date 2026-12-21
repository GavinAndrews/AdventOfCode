---
algorithms: grid, simulation, cycle-detection
puzzle: A guard walks a lab map, turning right at every obstacle, until she leaves. Part 1 counts the squares she visits; part 2 counts the places a new obstacle would trap her in a loop.
---

Walk the guard: step forward, or turn right when blocked, until she leaves the map. The squares she visits are part 1.

A new obstacle can only matter on a square she visits, so part 2 tries just those. With the obstacle in place, walk her again: it is a loop if she is ever on the same square facing the same way twice.
