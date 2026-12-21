---
algorithms: dijkstra, state-space-search, priority-queue
puzzle: A crucible carries lava across a city of blocks, losing heat in each one, and must turn after at most three blocks in a line. Part 1 wants the least heat loss; part 2 uses ultra crucibles that go at least 4 and at most 10 blocks between turns.
---

A state is `(cell, direction, steps in a straight line)`, and Dijkstra with a heap finds the least heat loss. Part 1 allows at most 3 steps straight. The ultra crucible in part 2 must go 4 to 10 before it can turn or stop.

A smaller state space: only turns matter. From a block, turn and go 1 to 3 (or 4 to 10) blocks at once, and the state is just the block and whether the last move was across or along.
