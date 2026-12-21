---
algorithms: sets, cycle-detection
puzzle: A list of frequency changes is applied in order, starting from 0. Part 1 wants the frequency after one pass; part 2 keeps going round the list and wants the first frequency reached twice.
---

- **Part 1:** the frequency after applying every change once is just their sum.
- **Part 2:** keep going round the list with `itertools.cycle` and a set of every frequency seen, starting with 0, and stop at the first repeat. Each full pass shifts the whole path by part 1's sum, so a repeat comes when some pass's path lands on a value an earlier pass reached. Here that takes 141 passes, 144,424 changes in all.

The solution used to run at module level. It now has `read_changes` and `part2` functions, and the main checks the puzzle's five examples (`test.txt`–`test5.txt`) first.
