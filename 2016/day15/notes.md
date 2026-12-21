---
algorithms: chinese-remainder, brute-force, modular-arithmetic
puzzle: Discs with slots spin one position a second, and a capsule dropped at time t reaches disc k at t + k, passing only if that disc's slot is at position 0. Part 1 wants the first time to drop it so it falls through every disc; part 2 adds one more disc.
---

Written in Kotlin. The capsule dropped at time t reaches disc d at time t + d, and gets through when that disc's position, (start + t + d) mod size, is 0. The solution tries t = 0, 1, 2, ... until every disc passes.

- **Part 1:** t = 121,834.
- **Part 2:** with an extra disc of 11 positions below the rest, t = 3,208,099. Counting up to 3 million is quick.

The disc sizes are all prime, so this is the Chinese remainder theorem. The times that pass discs 1 to k repeat every product of their sizes, so the discs can be added one at a time, stepping in those strides. The page's table shows that sieve, but the Kotlin doesn't need it.

`Day15Test.kt` checks the puzzle's example (5) and both answers. The example is now in `test.txt` too. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python, and checks the example and both answers.
