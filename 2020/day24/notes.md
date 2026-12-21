---
algorithms: hex-grid, cellular-automaton, sets, regex
puzzle: Hexagonal floor tiles are flipped by walks from a reference tile. Part 1 counts the black tiles; part 2 runs the floor as a Game of Life for 100 days.
---

A regular expression splits each line into the moves `e`, `se`, `sw`, `w`, `nw` and `ne`. They step through axial hex coordinates, where `e` is one along x, `sw` one along y, and `se` both. Walking a line gives a tile. A set of black tiles makes a second flip of the same tile undo the first, and part 1 is the size of the set.

Part 2 runs a hex Game of Life for 100 days:

- a black tile with 0 or more than 2 black neighbours turns white;
- a white tile with exactly 2 turns black.

`day24.py` scans the black tiles' bounding box plus a margin each day. Counting neighbours only around the black tiles would be the sparse alternative.
