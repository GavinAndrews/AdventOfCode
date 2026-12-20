---
algorithms: brute-force
---

Written in Python. Containers of the same size count as different containers, so it chooses by position: 20 containers make 2²⁰, about a million, subsets. `itertools.combinations` walks them size by size, counting those that hold exactly 150 litres.

- **Part 1:** 1,638 combinations.
- **Part 2:** the fewest containers that work is 4, and 17 combinations use 4.

The puzzle's example (containers 20, 15, 10, 5, 5 and 25 litres: 4 combinations, 3 with two containers) is now in `test.txt`, and `day17.py` checks it.
