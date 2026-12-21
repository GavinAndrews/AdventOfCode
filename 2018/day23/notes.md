---
algorithms: manhattan-geometry, space-partitioning, priority-queue, branch-and-bound
puzzle: Nanobots each have a position and a signal radius. Part 1 counts the bots in range of the strongest; part 2 wants the point in range of the most bots, nearest the origin.
---

Each nanobot reaches every point within its radius, measured by Manhattan distance.

- **Part 1:** count the bots within the strongest bot's range.
- **Part 2:** find the point in range of the most bots, nearest the origin. The coordinates run to hundreds of millions, so the search works on boxes instead of points:
  - Start with a power-of-two cube round every bot.
  - A bot reaches a box when its distance to the box's nearest point (its position clamped into the box) is within its radius. The number of bots reaching a box is an upper bound for every point inside it.
  - A heap holds the boxes: most bots first, then nearest the origin, then smallest. The best box is split into eight.
  - The first single point off the heap is the answer, after only 102 boxes. It is in range of 974 bots.

`day23.py` is a branch-and-bound search that runs in under two seconds, with no solver library needed. The part 2 example, which was saved as `input2.txt`, is now `test2.txt`; `test.txt` holds the part 1 example. The main asserts both.
