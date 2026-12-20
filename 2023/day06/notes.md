---
algorithms: brute-force, closed-form
---

Holding the button for `p` of `t` milliseconds travels `p * (t - p)`. The original solution simply tries every `p`. Even part 2's single long race is only tens of millions of tries, entered as a hand-joined second input file.

The quick way: `p(t - p) > d` holds strictly between the roots of a quadratic, so `isqrt` counts the whole numbers between them exactly.
