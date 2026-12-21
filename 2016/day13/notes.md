---
algorithms: bfs, bit-manipulation, grid
puzzle: The office is an infinite grid where a formula of x, y and a favourite number decides which squares are walls. Starting at (1, 1), part 1 wants the fewest steps to (31, 39) and part 2 how many squares can be reached in at most 50 steps.
---

Written in Kotlin. A square (x, y) is open when x² + 3x + 2xy + y + y² plus the favourite number (1,362) has an even number of 1 bits. Otherwise it is a wall, and negative coordinates are off limits. Neighbours are worked out on the fly, so the maze needs no fixed size.

- **Part 1:** a breadth-first search from (1, 1) reaches (31, 39) in 82 steps.
- **Part 2:** 138 squares can be reached in at most 50 steps. The Kotlin counts them by running a separate search to every open square in a 52 × 52 box, keeping those within 50 steps. One search from (1, 1), stopped at depth 50, would count the same squares in one go.

There are no Kotlin tests for this day. `main` reads the input by its old `main/aoc2016/...` path, and the example (favourite number 10, (7, 4) in 11 steps) is now in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python, and checks the example and both answers.
