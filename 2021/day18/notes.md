---
algorithms: trees, recursive-descent, stack
---

Snailfish numbers are kept as a flat list of `[value, depth]`, which makes "the nearest number to the left or right" a neighbour in the list.

To reduce a number, repeat until nothing changes:

- explode the first pair nested four deep;
- otherwise split the first number of 10 or more.

Magnitude collapses the pairs from the deepest level up. Part 2 tries every ordered pair of numbers.
