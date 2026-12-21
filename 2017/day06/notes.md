---
algorithms: cycle-detection, simulation, hashing
puzzle: Each cycle empties the memory bank with the most blocks and hands them out one at a time to the banks after it. Part 1 counts the cycles until a state repeats; part 2 wants the length of that loop.
---

Written in Kotlin. A `Memory` data class holds the banks, and `next()` returns the state after one redistribution: empty the fullest bank (the lowest index on a tie) and hand its blocks out one at a time to the banks after it, wrapping round. Because it is a data class it can be a map key, so every state goes in a map from state to the cycle it was first seen.

- **Part 1:** count the cycles until a state comes round that is already in the map: 3,156.
- **Part 2:** the loop's length is the current cycle minus the one where that state was first seen: 3,156 − 1,546 = 1,610.

There are no Kotlin tests for this day, and `main` reads the input by its old `main/aoc2017/...` path. The puzzle's example, `0 2 7 0` (5 and 4), is now in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the same steps in Python, and checks both the example and the answers.
