---
algorithms: simulation, dynamic-programming, counting-not-listing
---

The beams only move down, so sweep the rows keeping the set of columns that hold a beam. A splitter turns column `c` into `c-1` and `c+1`, and the set merges beams that land together. Part 1 counts the splits.

Part 2 counts timelines, and every split doubles them. Instead of a set, keep a count of timelines per column, adding counts where paths merge: the same sweep as a dynamic programme.
