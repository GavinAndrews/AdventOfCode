---
algorithms: cellular-automaton, grid, bfs
puzzle: A grid of octopuses gains energy each step, and those over 9 flash and energise their neighbours. Part 1 counts the flashes in 100 steps; part 2 wants the first step on which they all flash together.
---

Each step, every octopus gains 1. Any that pass 9 flash, which adds 1 to their eight neighbours and can set off more flashes in a wave, worked through with a queue. Flashers reset to 0. Part 1 counts the flashes in 100 steps, and part 2 finds the first step where they all flash together.
