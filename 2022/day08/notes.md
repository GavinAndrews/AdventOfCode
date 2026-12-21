---
algorithms: grid
puzzle: A grid of tree heights. Part 1 counts the trees visible from outside the grid; part 2 wants the best scenic score, how far a tree can see in all four directions multiplied.
---

Part 1: a tree is visible if it is taller than every tree between it and some edge. Sweep in from each side, keeping the tallest seen so far.

Part 2: from each tree, look in each direction up to the first tree at least as tall, and multiply the four viewing distances.
