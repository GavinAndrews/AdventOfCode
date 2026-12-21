---
algorithms: constraint-propagation, bit-manipulation, backtracking
puzzle: A damaged circuit board's traces must be deduced so that they form a single closed loop round the obstructions. Part 1 times a print of the traces that can be deduced so far; part 2 times the fully repaired board.
---

Each tile is a 6-bit mask of the pipe shapes it could still be. Part 1 is local deduction:

- A connection has to be matched by the neighbour.
- So shapes that point at a wall, or at a neighbour that can't point back, are dropped.
- Shapes that don't point at a neighbour that must point back are dropped too.
- A queue repeats this until nothing changes.

The deduction is deliberately local: a full search would deduce more than the puzzle counts.

Part 2 needs a single closed loop through every tile. Following only the certain connections gives chains of tiles. When two ends of the same chain are neighbours, joining them would close a loop too small to hold the other tiles, so that connection is ruled out. The deduction and the loop rule feed each other until neither changes anything, and on the real input that solves the whole board. Backtracking over the tile with the fewest shapes left is there only as a fallback, and the search goes on after the first solution to make sure the answer is unique.
