---
algorithms: cellular-automaton, grid, bfs
---

Each step, every octopus gains 1. Any that pass 9 flash, which adds 1 to their eight neighbours and can set off more flashes in a wave, worked through with a queue. Flashers reset to 0. Part 1 counts the flashes in 100 steps, and part 2 finds the first step where they all flash together.
