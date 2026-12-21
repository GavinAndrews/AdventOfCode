---
algorithms: grid, simulation, flood-fill
puzzle: A robot pushes boxes around a warehouse by a list of moves. Part 1 sums the boxes' GPS coordinates; part 2 does so in a warehouse where everything is twice as wide.
---

A move pushes everything in a line ahead of the robot. Collect the cells that would move: from the robot, keep adding the cell ahead of each collected box. If any of them hits a wall, nothing moves.

In part 2 the boxes are two cells wide, so a vertical push can fan out into a tree of boxes. The same collection works if adding half a box always adds its other half too, gathering the boxes like a flood fill.
