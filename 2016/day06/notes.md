---
algorithms: hash-map, sorting
---

Written in Kotlin: a map of letter counts for each column, then each column's counts sorted to pick a letter.

- **Part 1:** the most common letter of each column: `tzstqsua`.
- **Part 2:** the least common: `myregdnr`.

The input is built so that there is never a tie at the end. In every column of the 572 messages, 24 letters appear exactly 22 times, one letter 23 times and one 21 times. The page shows those two standing out once enough messages have been counted.

`Day6Test.kt` checks both answers. The puzzle's example (`easter` and `advent`) is now in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the counts in Python, and checks the example and both answers.
