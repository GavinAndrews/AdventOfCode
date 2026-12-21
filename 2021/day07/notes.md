---
algorithms: brute-force, closed-form
puzzle: Crab submarines must all move to one horizontal position. Part 1 has each step cost 1 fuel; part 2 has the nth step cost n; both want the least total fuel.
---

Try every alignment position and add up the fuel.

- In part 1 a move of `d` costs `d`, so the best position is the median.
- In part 2 it costs the triangle number `d(d+1)/2`, which puts the best position within a step of the mean.
