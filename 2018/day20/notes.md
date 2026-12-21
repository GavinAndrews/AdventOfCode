---
algorithms: parsing, stack, sets, bfs, trees, grid
puzzle: A regex describes every route through a facility of rooms and doors, with branches in brackets. Part 1 wants the most doors needed to reach any room; part 2 counts the rooms at least 1000 doors away.
---

The regex describes every route through the facility. The solution walks it once, left to right, holding the *set* of rooms the routes so far could have reached:

- A direction moves every room in the set and records the door it went through, both ways round.
- `(` pushes the current set, with an empty set to collect the branches' ends, onto a stack.
- `|` adds the branch just finished to the collected ends and starts the next branch from the pushed set.
- `)` adds the last branch and carries on from all the ends together.

A breadth-first search from the start then counts the doors to every room.

- **Part 1:** the largest count.
- **Part 2:** the rooms whose count is 1000 or more.

The input describes a tree: 10,000 rooms and 9,999 doors, so every room has exactly one route from the start.

The main checks the puzzle's five examples (`test.txt`–`test5.txt`: 3, 10, 18, 23 and 31 doors) before printing the answers.
