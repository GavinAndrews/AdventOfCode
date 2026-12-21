---
algorithms: manhattan-geometry, closed-form
puzzle: An image of galaxies, in which empty rows and columns have expanded. Part 1 sums the distances between all pairs when each empty line is doubled; part 2 when it is a million times wider.
---

Every empty row and column grows. A galaxy's new coordinate is its old one, plus the growth for each empty line before it.

The sum of Manhattan distances over all pairs splits into an x sum and a y sum. With the coordinates sorted, each sum is a single pass. Part 2 is the same with a growth factor of a million.
