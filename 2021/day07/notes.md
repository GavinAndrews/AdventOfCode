---
algorithms: brute-force, closed-form
---

Try every alignment position and add up the fuel.

- In part 1 a move of `d` costs `d`, so the best position is the median.
- In part 2 it costs the triangle number `d(d+1)/2`, which puts the best position within a step of the mean.
