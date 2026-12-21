---
algorithms: bit-manipulation, closed-form
puzzle: Boarding passes use F/B and L/R letters to halve the rows and seats down to one. Part 1 wants the highest seat ID; part 2 the one missing ID that is your seat.
---

Each boarding pass is a binary space partition. Seven F/B letters halve the 128 rows and three L/R letters halve the 8 seats, so the pass is a 10-bit binary number with B and R as 1. The seat ID, `row × 8 + column`, is that number itself. The solution swaps the letters for digits and calls `int(..., base=2)`.

- **Part 1:** the largest ID.
- **Part 2:** your seat is the one ID missing between the smallest and the largest. The solution sums the series from smallest to largest with `n(n+1)/2` twice and takes away the sum of the IDs.

`test.txt` holds the four example passes from the puzzle. They have no gap, so they only check part 1.
