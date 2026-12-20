---
algorithms: brute-force, permutations
---

Find the two entries, then three, that add up to 2020, and multiply them. The solution tries every combination in turn with `itertools.combinations` and stops at the first that fits: 17,439 pairs and about a million triples for 200 entries, which is instant.

With the entries sorted, a two-pointer walk (smallest plus largest, moving one end inwards) finds the pair in one pass. Fixing each third number and walking the rest finds the triple in `n²`. The visualisation's grid shows why that works: the pairs below and above 2020 meet along a staircase.

`test.txt` holds the puzzle's six-number example.
