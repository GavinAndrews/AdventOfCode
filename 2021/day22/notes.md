---
algorithms: inclusion-exclusion, 3d
---

Keep a signed tally of cuboids. For each new step, add a cancelling cuboid for its overlap with every cuboid already in the tally. Then, if the step turns cubes on, add the cuboid itself.

The cubes that are on are the signed sum of the volumes. Part 1 just clips the steps to the -50..50 region.
