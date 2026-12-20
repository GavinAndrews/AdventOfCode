---
algorithms: linear-algebra, closed-form
---

Pressing A `a` times and B `b` times must land exactly on the prize: two linear equations in `a` and `b`. The determinant is never 0 in the input (an assert checks this), so there is exactly one solution, by Cramer's rule. The prize is winnable when that solution is whole and not negative.

Part 2 adds 10^13 to the prize. The formula doesn't care how big the numbers are.
