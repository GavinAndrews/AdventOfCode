---
algorithms: brute-force, sorting
puzzle: A spreadsheet of numbers. Part 1's checksum adds up each row's largest minus smallest value; part 2 finds the one pair in each row where one divides the other evenly, and adds up those quotients.
---

Written in Kotlin. The sheet is read into a map from `Position(x, y)` to value.

- **Part 1:** for each row, scan for the smallest and largest values and add up their differences: 47,623.
- **Part 2:** each row has exactly one pair where one value divides the other; try every ordered pair in the row (sorted largest first) and add up the quotients: 312.

`Day2Test.kt` checks both answers; its file paths still point at the old `main/aoc2017/...` layout. The puzzle's examples are now in `test.txt` (checksum 18) and `test2.txt` (quotients 9). The Kotlin splits rows on tabs and assumes the sheet is square, so it can't read them: they are space-separated and ragged. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats both parts in Python (splitting on any whitespace) and checks the examples and the answers.
