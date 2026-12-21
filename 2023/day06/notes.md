---
algorithms: brute-force, closed-form
puzzle: Boat races: holding the button longer makes the boat faster but leaves less time to move. Part 1 multiplies the number of ways to beat the record in each race; part 2 reads the races as one long race.
---

Holding the button for `p` of `t` milliseconds travels `p * (t - p)`. The original solution simply tries every `p`. Even part 2's single long race is only tens of millions of tries, entered as a hand-joined second input file.

The quick way: `p(t - p) > d` holds strictly between the roots of a quadratic, so `isqrt` counts the whole numbers between them exactly.
