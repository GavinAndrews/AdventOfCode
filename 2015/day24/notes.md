---
algorithms: brute-force, recursion, backtracking
puzzle: Santa's packages must be split into three groups of equal weight (four in part 2). The group in the passenger compartment should have the fewest packages, and among those the smallest product of weights; that product is the answer.
---

Written in Python. Every group must weigh a third of the total (a quarter in part 2), so the target is known before searching.

1. Try front groups by size, smallest first. For the first size with any group of exactly the target weight, sort those groups by quantum entanglement, the product of their weights.
2. Take the first that leaves packages which can still be split into the other equal groups. `split` checks that recursively, and returns the split it found so the page can draw it.

- **Part 1:** 3 groups of 520: 6 packages in front, entanglement 11,846,773,891.
- **Part 2:** 4 groups of 390: 4 packages in front, entanglement 80,393,059.

The weights are all different (1, 2, 3, then primes up to 113), so a group can be removed by value. In both parts the best front group's leftovers split evenly at once. The puzzle's example (packages 1–5 and 7–11: 99 and 44) is now in `test.txt`, and `day24.py` checks it.
