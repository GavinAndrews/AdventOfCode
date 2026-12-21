---
algorithms: simulation, dynamic-programming, counting-not-listing
puzzle: A tachyon beam falls through a manifold and splits at each ^ into beams on either side. Part 1 counts the splits; part 2 counts the timelines a single particle could take.
---

The beams only move down, so sweep the rows keeping the set of columns that hold a beam. A splitter turns column `c` into `c-1` and `c+1`, and the set merges beams that land together. Part 1 counts the splits.

Part 2 counts timelines, and every split doubles them. Instead of a set, keep a count of timelines per column, adding counts where paths merge: the same sweep as a dynamic programme.
