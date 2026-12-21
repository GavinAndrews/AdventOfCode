---
algorithms: manhattan-geometry, grid, brute-force
puzzle: Each grid cell belongs to the coordinate nearest to it by Manhattan distance. Part 1 wants the largest area that doesn't go on for ever; part 2 counts the cells whose distances to all the coordinates total less than 10,000.
---

Each cell belongs to the coordinate nearest to it by Manhattan distance; a cell tied between two belongs to neither. The solution checks every cell of the coordinates' bounding box.

- **Part 1:** the largest finite area. An area that reaches the box's edge carries on for ever. Beyond the box, the nearest coordinate along any outward line never changes, so those areas don't count. Here 20 of the 50 areas are infinite, and the largest of the rest has 3,401 cells.
- **Part 2:** the cells whose total distance to every coordinate is under 10,000. Only the box needs checking, because stepping outwards from its edge moves away from every coordinate. An assert confirms that no qualifying cell touches the edge.

The solution used to run at module level. It now has `read_points` and `solve(points, limit)` functions, and the main checks the puzzle's example (`test.txt`: 17, and 16 with a limit of 32).
