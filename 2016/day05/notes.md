---
algorithms: hashing, brute-force
puzzle: A door's password comes from MD5 hashes of the door ID followed by 0, 1, 2, ..., counting only hashes that start with five zeros. Part 1 takes the sixth hex digit of each of the first eight; part 2 reads the sixth digit as a position (0–7, first come first served) and the seventh as the character to put there.
---

Written in Kotlin. It MD5s the door ID followed by 0, 1, 2, ..., and a hash is interesting when its hex starts with five zeros.

- **Part 1:** the sixth hex digit of each of the first eight interesting hashes: `f97c354d`.
- **Part 2:** the sixth digit is a position (0–7; others are skipped, and only the first hash for each position counts) and the seventh is the character: `863dde27`. That takes about 25 million hashes and 27 interesting ones.

`Day5Test.kt` checks the puzzle's example door `abc` (`18f47a30` and `05ace8e3`) and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python, which takes about a minute, and checks all four values.
