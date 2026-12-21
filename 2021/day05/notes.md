---
algorithms: grid, hash-map
puzzle: Lines of hydrothermal vents are horizontal, vertical or diagonal at 45°. Part 1 counts the points where two or more horizontal or vertical lines overlap; part 2 adds the diagonals.
---

Each vent line is horizontal, vertical or at exactly 45 degrees, so step along it one point at a time using the sign of `dx` and `dy`. A `Counter` of the points gives the overlaps. Part 1 uses only the horizontal and vertical lines, and part 2 adds the diagonals.
