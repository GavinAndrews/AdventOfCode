---
algorithms: hash-map, brute-force
puzzle: A list of box IDs. Part 1's checksum multiplies the number of IDs with some letter exactly twice by those with some letter exactly three times; part 2 finds the two IDs that differ at one position and keeps their shared letters.
---

- **Part 1:** count each ID's letters. The checksum is the number of IDs with some letter exactly twice, times the number with some letter exactly three times. An ID can count towards both.
- **Part 2:** the two IDs that differ at exactly one position, and the letters they share. With 250 IDs there are about 31,000 pairs, so the solution compares every one. Most pairs differ at 5 or 6 of the 26 positions; just one pair differs at a single position.

The solution used to run at module level. It now has `read_ids`, `part1` and `part2` functions, and the main checks the puzzle's two examples (`test.txt`: 12; `test2.txt`: fgij) first.
