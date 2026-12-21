---
algorithms: dynamic-programming, grid, brute-force
puzzle: Each fuel cell in a 300 × 300 grid has a power level made from its coordinates and the grid serial number. Part 1 finds the 3 × 3 square with the most power; part 2 allows any square size.
---

Every cell of the 300 × 300 grid gets a power level from its coordinates and the serial number. Take rack ID *x* + 10, multiply by *y*, add the serial, multiply by the rack ID again, and keep the hundreds digit minus 5.

- **Part 1:** the 3 × 3 square with the largest total.
- **Part 2:** the square of any size with the largest total.

A summed-area (prefix-sum) table holds, at each cell, the sum of everything above and to its left. Any square's total is then four look-ups: the bottom-right corner, minus the strips above and to the left, plus the top-left corner that was taken away twice. For each size, numpy computes every square's total at once from four shifted slices of the table, and `argmax` finds the best. All 300 sizes take a fraction of a second.

The best totals fall away as the squares grow. The average cell is −0.5, so a big square mostly collects small losses.
