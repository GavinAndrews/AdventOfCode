---
algorithms: hash-map, sorting, parsing
puzzle: Each room is an encrypted name, a sector ID and a checksum, and is real if the checksum is its five most common letters (ties alphabetical). Part 1 adds up the real rooms' sector IDs; part 2 decrypts the names by shifting each letter forward by the sector ID, to find where North Pole objects are stored.
---

Written in Kotlin. For each room it counts the letters of the name, sorts them by count (most first) and then alphabetically, and compares the first five with the checksum.

- **Part 1:** the real rooms' sector IDs add up to 137,896.
- **Part 2:** each real name is decrypted by shifting every letter forward by the sector ID (mod 26), with dashes as spaces. The solution prints the rooms whose names start with "northpole": `northpole object storage` is in sector 501.

There are no Kotlin tests for this day. `main` reads the input by its old `main/aoc2016/...` path. The part 1 example (sum 1,514) is in `test.txt`, and `test2.txt` holds the North Pole room's line from the input. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the checks in Python, and checks the example, the puzzle's decryption example and both answers.
