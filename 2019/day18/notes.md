---
algorithms: bfs, dijkstra, bit-manipulation, state-space-search, networkx
puzzle: A vault of keys and doors, where each door opens only once its key is held. Part 1 wants the fewest steps to collect every key; part 2 splits the vault into four, with a robot in each.
---

Collect every key in a vault; a door stays shut until its key is held.

- **Searching key to key:** from the start and from every key, a breadth-first search finds each other key's distance and the doors on the way. The doors are kept as a bitmask, door C being bit 2.
- **The search:** Dijkstra over states of (where the robots are, which keys are held). From a state, a robot may go straight to any key it doesn't hold whose doors it can open, at that key's distance. The first time the all-keys state comes off the queue, its cost is the answer.
- **Part 2:** the start and its four neighbours become walls, and the four diagonal tiles become robots, one per quarter, sharing their keys. The same search, with four positions in the state.

The first `part1()` builds the key-to-key routes with `networkx` and tries every order of keys depth-first, cutting off longer routes. That finds the part 1 answer only after a very long time, so `fewest_steps()` was added, which solves both parts in a few seconds. The old `part1()` no longer runs on import.

`test.txt` to `test5.txt` are the puzzle's part 1 examples (8, 86, 132, 136 and 81 steps), and `test6.txt` to `test9.txt` the part 2 examples (8, 24, 32 and 72), taken from the puzzle text.
