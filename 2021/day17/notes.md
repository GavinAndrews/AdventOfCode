---
algorithms: brute-force, closed-form
puzzle: A probe is launched at a target area, slowed by drag and pulled by gravity. Part 1 wants the highest height any successful shot reaches; part 2 counts the launch velocities that hit the target.
---

The x and y motions are independent. Part 1 has a closed form: the probe comes back down through `y = 0` at its launch speed, so the best upward speed is one less than the depth of the target's bottom, and the peak is a triangle number.

Part 2 tries every velocity within the bounds that could hit, and simulates each.
