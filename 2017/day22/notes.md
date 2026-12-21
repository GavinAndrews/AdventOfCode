---
algorithms: simulation, grid, hash-map
puzzle: A virus carrier on an infinite grid turns, changes the node it is on, and moves forward each burst. Part 1 has clean and infected nodes over 10,000 bursts; part 2 adds weakened and flagged states over ten million; both count the bursts that infect a node.
---

The carrier walks an infinite grid, so the solution keeps only the non-clean nodes in a dict keyed by (row, column). Directions are (dr, dc): turning right is (dc, −dr), turning left (−dc, dr), and reversing negates both. One `bursts` function runs either part, given the cycle of node states as a dict.

- **Part 1:** clean ↔ infected, turning left on clean and right on infected. In 10,000 bursts, 5,565 infect a node. The carrier soon leaves the starting map and builds a long diagonal "highway", much like Langton's ant.
- **Part 2:** clean → weakened → infected → flagged → clean, adding straight on (weakened) and reverse (flagged). Ten million bursts take about 5 seconds; 2,511,978 of them infect. The infection spreads as a slowly growing blob, not a highway.

The solution used to run at module level. It now has `read_grid` and `bursts` functions (with a trace hook for the page), and the main checks the puzzle's examples (`test.txt`: 41 after 70 bursts, 5,587 after 10,000, 26 after 100 in part 2) first. The 10,000,000-burst example is left to the page's build.
