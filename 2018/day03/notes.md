---
algorithms: grid, brute-force
puzzle: Each elf claims a rectangle of the fabric. Part 1 counts the square inches inside two or more claims; part 2 finds the one claim that overlaps no other.
---

Each claim is a rectangle on a 1000 × 1000 sheet of fabric. The solution paints them all onto a numpy array of counts, each claim one slice `+= 1`.

- **Part 1:** the number of cells with a count above 1, here 107,043 square inches.
- **Part 2:** the one claim whose whole rectangle still reads 1: it overlaps no other claim.

The solution used to run at module level. It now has `read_claims`, `paint` and `solve` functions, and the main checks the puzzle's example (`test.txt`: 4 and claim #3) first.
