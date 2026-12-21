---
algorithms: hashing, sets, sorting
puzzle: Each line is a passphrase of words. Part 1 counts those with no word twice; part 2 those where no two words are anagrams of each other.
---

Written in Kotlin. Each passphrase's words go into a set one by one; a word already in the set makes the passphrase invalid.

- **Part 1:** no word may repeat: 337 of the 512 passphrases are valid.
- **Part 2:** no two words may be anagrams. Sorting each word's letters before it goes in the set turns anagrams into the same word, so this is part 1's check on the sorted words: 231 are valid.

`Day4Test.kt` checks the puzzle's part 1 example (`test.txt`: 2 valid) and both answers; its file paths still point at the old `main/aoc2017/...` layout. The part 2 examples are now in `test2.txt` (3 valid). There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the check in Python, and checks both examples and the answers.
