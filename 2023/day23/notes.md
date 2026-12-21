---
algorithms: dfs, longest-path, bit-manipulation, grid
puzzle: A map of forest paths with slopes. Part 1 wants the longest walk that never repeats a square, obeying the slopes; part 2 ignores the slopes.
---

The trails are one-wide corridors that meet at a few junctions. Compress the map to those junctions (about 36 nodes), with each corridor as one weighted edge; in part 1 a corridor can only be walked the way its slopes point.

The longest walk is then the longest simple path in that small graph: a depth-first search over every route, with the visited junctions kept as bits in an integer. The end has only one neighbouring junction, and once a route reaches it the only sensible move is straight to the end, so the search stops there. Part 2 makes the slopes ordinary path; its search takes about 20 seconds.

The main checks the puzzle's example (`test.txt`: 94 and 154).
