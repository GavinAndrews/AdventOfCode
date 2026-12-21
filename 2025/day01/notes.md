---
algorithms: modular-arithmetic, simulation
puzzle: A safe's dial shows 0 to 99 and starts at 50, and a list of left and right rotations turns it. Part 1 counts the rotations that end on 0; part 2 counts every click that passes 0.
---

The dial has 100 positions, so a position is a number mod 100. Python's `%` always gives 0..99, even for negative numbers, so left and right turns are handled the same way.

Part 1 counts the rotations that end on 0.

Part 2 also counts every pass through 0 during a turn. To do that, stop wrapping and track an unbounded position. The zeros crossed by a move are then the multiples of 100 between its start and end, a difference of two floor divisions. The start is never counted (it was counted as the end of the last move), and the end is.
