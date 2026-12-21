---
algorithms: simulation, sorting, bfs
puzzle: Bricks of sand fall and settle on top of one another. Part 1 counts the bricks that could be removed without others falling; part 2 sums, for each brick, how many would fall if it went.
---

Drop the bricks lowest first, keeping the top height over every `(x, y)` column and the brick it belongs to. A brick comes to rest one above the highest top under its footprint, and the bricks that reach that height under it are its supports.

Part 1 counts the bricks that can go, because everything resting on them has another support. Part 2 removes each brick in turn and spreads the chain reaction with a queue: a brick falls once all its supports have fallen.

The main checks the puzzle's example (`test.txt`: 5 and 7).
