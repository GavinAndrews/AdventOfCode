---
algorithms: simulation, parsing
puzzle: The look-and-say game describes a number by its runs of digits, so 1211 becomes 111221. Starting from a given number, part 1 asks for the length after 40 rounds and part 2 after 50.
---

Written in Python. One round of look-and-say reads the digits as runs of the same digit and writes each run as its length followed by the digit: 1211 becomes 111221. `itertools.groupby` gives exactly those runs.

The length grows by about 30% a round, settling at Conway's constant (1.3036…), so 50 rounds reach a few million digits: still fine as a string.

- **Part 1:** after 40 rounds, 252,594 digits.
- **Part 2:** after 50, 3,579,328.

`day10.py` now checks the puzzle's example, the five rounds from 1 to 312211.
