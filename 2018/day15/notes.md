---
algorithms: simulation, bfs, grid, brute-force
puzzle: Elves and goblins fight in a cave, each unit in reading order moving towards the nearest enemy and attacking. Part 1 wants the full rounds times the hit points left; part 2 raises the elves' attack power until they win without losing a single elf.
---

A turn-based battle. Positions are (row, column) pairs, so sorting them gives reading order, which breaks every tie. Each round, units act in reading order. On its turn a unit:

- **Moves**, unless an enemy is already next to it. One breadth-first search from the unit gives its distance to every square it can reach; the goal is the nearest open square next to an enemy. A second search, back from that goal, gives each square's distance to it, and the unit steps to its neighbour closest to the goal.
- **Attacks** the adjacent enemy with the fewest hit points (ties: reading order). Units start with 200 hit points and attack power 3.

Combat ends when a unit finds no enemies at the start of its turn. The outcome is full rounds × hit points left.

- **Part 1:** the outcome of the battle as given. Here the goblins win after 68 full rounds.
- **Part 2:** the elves' attack power rises from 4 until no elf dies; an elf death raises `ElfDied` to abandon the battle. Here 17 is the first that works.

The main checks all six of the puzzle's battles (`test.txt`–`test6.txt`), with both parts wherever the puzzle gives them. The page's build subclasses `Model` to snapshot every round.
