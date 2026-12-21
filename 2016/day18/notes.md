---
algorithms: cellular-automaton, bit-manipulation
puzzle: Each row of floor tiles is made from the row above by rules about the three tiles above it, which decide whether a tile is a trap. Part 1 counts the safe tiles in 40 rows, part 2 in 400,000.
---

The puzzle gives four trap rules, but they all come down to one: a tile is a trap when exactly one of the tiles above-left and above-right is a trap. The tile straight above doesn't matter, and off the edge counts as safe. That is the cellular automaton rule 90, which is why the rows draw Sierpinski triangles.

The solution holds a row as an integer, bit i set for a trap at tile i. The next row is then `(row << 1) ^ (row >> 1)`, trimmed to the width: one operation per row, however wide.

- **Part 1:** 40 rows of 100 tiles hold 1,951 safe tiles.
- **Part 2:** 400,000 rows hold 20,002,936, a little over half, steady all the way down.

The solution used to run at module level. It now has `read_row` and `safe_tiles` functions (with a trace hook for the page). The main checks the puzzle's two examples first (`test.txt`: 6 safe in 3 rows; `test2.txt`: 38 in 10).
