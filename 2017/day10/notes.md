---
algorithms: hashing, simulation, bit-manipulation
---

Written in Kotlin. A `HashString` class holds the circular list and reverses a section by copying it out backwards and writing it back, wrapping the indices round.

- **Part 1:** the input's numbers are the lengths, for one round over 0–255. For each length, reverse that many elements from the current position, then move on by the length plus the skip size, which grows by one each time. The answer is the first two elements multiplied: 143 × 137 = 19,591.
- **Part 2:** the input's characters are the lengths, plus 17, 31, 73, 47, 23. Position and skip carry over across 64 rounds, and each block of 16 numbers is then XORed into one byte, written as hex. The result is the knot hash, used again on day 14.

`Day10Test.kt` checks the puzzle's examples (12 on a 5-element list, and the four example hashes) and both answers. Its file paths still point at the old `main/aoc2017/...` layout. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the same steps in Python and checks them against the test's expected values.
