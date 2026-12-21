---
algorithms: simulation, grid, manhattan-geometry
puzzle: Memory squares are numbered in a spiral outwards from 1. Part 1 wants the steps from the input's square back to square 1; part 2 fills the spiral with sums of the neighbours already written and wants the first value larger than the input.
---

Written in Kotlin. The spiral is walked one square at a time: from square 1 at (0, 0), turn left whenever the square to the left is still empty, then step on. A map from position to number records the squares filled so far.

- **Part 1:** square 312,051 is at (−151, −279), on ring 279, so it is 151 + 279 = 430 steps from home.
- **Part 2:** the same walk writes into each square the sum of its already-written neighbours, diagonals included, and remembers the first sum past the input. The sums grow so fast that the 61st square, 312,453, is already past it.

Part 1 could be worked out from ring arithmetic (ring r ends at (2r + 1)²) without walking. Walking does both parts in one pass, though.

`Day3Test.kt` checks the puzzle's four part 1 examples (squares 1, 12, 23, 1,024: 0, 3, 2, 31) and both answers; its file paths still point at the old `main/aoc2017/...` layout. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the walk in Python and checks it against the tests' values.
