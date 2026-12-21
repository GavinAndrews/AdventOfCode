---
algorithms: simulation
puzzle: A list of jump offsets: the program jumps by the offset under it and then changes that offset, until it leaves the list. Part 1 adds 1 to each offset used; part 2 takes 1 away instead from offsets of 3 or more; both count the jumps.
---

Written in Kotlin: a while loop over a mutable list of offsets. Jump by the offset under the pointer, then change that offset, and count the jumps until the pointer leaves the list.

- **Part 1:** every offset goes up by 1 after use: 358,309 jumps.
- **Part 2:** an offset of 3 or more goes down by 1 instead. Offsets the pointer has passed settle into 2s and 3s, so it creeps forward and the run takes 28,178,177 jumps. The middle of the list is visited most.

`Day5Test.kt` checks the puzzle's example (`test.txt`: 5 and 10) and both answers; its file paths still point at the old `main/aoc2017/...` layout. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the loop in Python and checks it against the test's values.
