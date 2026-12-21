---
algorithms: grid, flood-fill
puzzle: A heightmap of the sea floor. Part 1 sums the risk levels of the low points; part 2 multiplies the sizes of the three largest basins walled off by 9s.
---

The low points are lower than all four neighbours. A basin is the flood fill from a low point that stops at height 9. Multiply the three largest basins' sizes.
