---
algorithms: hashing, memoisation, brute-force
puzzle: Keys come from MD5 hashes of a salt followed by 0, 1, 2, ...: an index is a key if its hash has a character three times in a row and one of the next 1,000 hashes has it five times in a row. Part 1 wants the index of the 64th key; part 2 hashes every hash 2,016 more times first.
---

Written in Kotlin. It hashes the salt followed by 0, 1, 2, ... with MD5. A hash is a key if it contains a character three times in a row (only the first such triple counts) and one of the next 1,000 hashes has that character five times in a row. The answer is the index of the 64th key.

The solution keeps a sliding cache of the next 1,001 hashes, so each hash is computed only once even though every triple looks 1,000 ahead.

- **Part 1:** 16,106.
- **Part 2:** every hash is stretched by hashing its hex digest 2,016 more times, giving 22,423. That is about 45 million MD5s, which takes a minute or two.

`Day14Test.kt` checks the puzzle's example salt `abc` (22,728 and 22,551) and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python, and checks all four values.
