---
algorithms: brute-force, closed-form
---

The x and y motions are independent. Part 1 has a closed form: the probe comes back down through `y = 0` at its launch speed, so the best upward speed is one less than the depth of the target's bottom, and the peak is a triangle number.

Part 2 tries every velocity within the bounds that could hit, and simulates each.
