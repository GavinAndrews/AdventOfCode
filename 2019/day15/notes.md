---
algorithms: intcode, dfs, bfs, flood-fill, recursion
puzzle: An Intcode repair droid explores an unknown maze one move at a time, reporting walls and the oxygen system. Part 1 wants the fewest moves from the start to the system; part 2 how many minutes oxygen takes to fill the maze.
---

The Intcode program is a repair droid that can be told to move north, south, west or east. It answers whether it hit a wall, moved, or reached the oxygen system. The solution has its own small Intcode computer, whose `send` feeds one input and runs to the next output.

- **Mapping:** depth first. From each tile the droid tries every direction it hasn't seen. A wall is noted; an open tile is entered, explored the same way, and then left by the opposite move, so the droid is always back where the search expects it. That maps the whole area in 1,596 moves.
- **Part 1:** a breadth-first search over the open tiles, from the start to the system.
- **Part 2:** oxygen spreads one tile a minute from the system. A breadth-first search from the system gives each tile's minute; the answer is the largest.

The page's build records every tile the droid stands on, backtracking included. `test.txt` is the puzzle's small part 2 map, filled in 4 minutes, which the main checks first.
