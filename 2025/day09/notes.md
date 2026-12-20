---
algorithms: brute-force, coordinate-compression, flood-fill, dynamic-programming
---

Part 1 tries every pair of red tiles as opposite corners. The sides count tiles, so `|dx| + 1` by `|dy| + 1`.

Part 2 needs the rectangle to stay inside the loop the red tiles trace. The coordinates are huge, so compress them: keep only the x and y values where something changes, making a grid of a few hundred cells. Flood fill from outside marks the cells outside the loop, and a 2D prefix sum of those cells checks any rectangle in O(1). Rectangles are tried biggest first, so the first one that fits is the answer.
