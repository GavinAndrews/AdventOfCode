---
algorithms: simulation, manhattan-geometry, sets
puzzle: A list of turns (L or R) and distances leads through a city grid. Part 1 wants how far the end is from the start in blocks along the streets; part 2 wants the distance of the first block visited twice.
---

Written in Kotlin. The position holds a facing (0 north, 1 east, 2 south, 3 west). Each instruction turns it left or right, then walks one block at a time, adding each block to a set of visited positions.

- **Part 1:** the end of the walk is 161 blocks from the start, counting |x| + |y|.
- **Part 2:** the first block reached that is already in the set is 110 blocks away. With `quitOnMatch`, the walk stops there.

`Day1Test.kt` checks the example in `test.txt` (12) and both answers. The part 2 example (`R8, R4, R4, R8`, 4) is now in `test2.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the walk in Python, and checks all the puzzle's examples and both answers.
