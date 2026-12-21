---
algorithms: intervals, sorting
puzzle: A blacklist of ranges blocks IP addresses from 0 to 4,294,967,295. Part 1 wants the lowest address no range blocks; part 2 counts the allowed addresses.
---

Sort the blocked ranges by start, then merge: a range that starts at most one past the last merged block's end joins it (extending the end if it reaches further); otherwise it starts a new block. The gaps between merged blocks, plus any before the first and after the last up to 4,294,967,295, are exactly the allowed addresses.

- **Part 1:** the first gap's start: 22,887,907.
- **Part 2:** the gaps' sizes added up: 109. The input's 1,005 ranges merge into 110 blocks, and every one of the 109 gaps between them is a single address.

The solution used to run at module level. It now has `read_blocked`, `merge`, `gaps` and `solve` functions, with the highest address as a parameter. The main checks the puzzle's example first (`test.txt` over addresses 0–9: 3 is the lowest allowed, and 2 are allowed).
