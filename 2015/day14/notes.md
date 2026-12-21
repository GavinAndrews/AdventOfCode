---
algorithms: simulation, closed-form
puzzle: Reindeer race for 2,503 seconds, each alternating between flying at its own speed and resting for a set time. Part 1 asks how far the winner has gone; part 2 awards a point each second to whoever is in the lead and asks for the winner's points.
---

Written in Python. Each reindeer repeats a cycle: fly at its speed for some seconds, then rest for some seconds.

1. After t seconds a reindeer has finished t // (fly + rest) whole cycles, plus up to `fly` seconds of flying in the cycle it's part-way through. That gives its distance directly, with no stepping.
2. For part 2, work out every distance after each second from 1 to 2,503, and give a point to each reindeer level with the leader.

- **Part 1:** Cupid flies furthest, 2,696 km.
- **Part 2:** Rudolph scores the most points, 1,084, by leading early and often, though Cupid finishes ahead.

The puzzle's Comet and Dancer example (1,120 km; 689 points after 1,000 seconds) is now in `test.txt`, and `day14.py` checks it.
