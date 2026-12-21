---
algorithms: parsing
puzzle: A long string of digits is treated as a circle. Part 1 adds up every digit that matches the next one round; part 2 every digit that matches the one halfway round.
---

Written in Kotlin: one loop over the digits, treating the string as a circle. A function chosen per part picks the digit to compare with, and every digit that matches it is added up.

- **Part 1:** compare with the next digit (wrapping from the last back to the first): 1,343.
- **Part 2:** compare with the digit halfway round: 1,274. Matches come in pairs across the circle, so the total is always even, twice the sum over one half.

`Day1Test.kt` checks all nine of the puzzle's examples and both answers; its file path still points at the old `main/aoc2017/...` layout. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats both parts in Python and checks them against the tests' values.
