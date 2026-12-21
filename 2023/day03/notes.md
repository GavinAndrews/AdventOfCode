---
algorithms: grid, parsing
puzzle: An engine schematic of numbers and symbols. Part 1 sums the numbers next to a symbol; part 2 sums the gear ratios of the * symbols next to exactly two numbers.
---

Find every number in the schematic with its row and column span. A number counts in part 1 if a symbol touches any cell around it.

For part 2, a gear is a `*` touching exactly two numbers. Group the numbers by the `*` cells they touch, and multiply each pair.
