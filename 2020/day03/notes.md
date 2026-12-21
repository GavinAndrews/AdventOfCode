---
algorithms: grid, simulation, modular-arithmetic
puzzle: A map of open squares and trees repeats endlessly to the right. Part 1 counts the trees hit going right 3, down 1 from the top left; part 2 multiplies the counts for five slopes.
---

The map repeats to the right without end, so it is never copied: square `(x, y)` is `rows[y][x % width]`. Each slope starts at the top left and steps right and down until it passes the bottom row, counting the trees it lands on.

- **Part 1:** the slope right 3, down 1.
- **Part 2:** multiplies the tree counts for five slopes. The `(1, 2)` slope steps `y` two at a time with `range(0, height, y_step)`.
