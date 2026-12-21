---
algorithms: cellular-automaton, cycle-detection, simulation, grid
puzzle: A 50 × 50 area of open ground, trees and lumberyards changes each minute by rules on each acre's eight neighbours. Part 1 wants trees × lumberyards after 10 minutes; part 2 after a billion.
---

A cellular automaton with three states, all updated at once from each acre's eight neighbours. Each minute builds a new grid from the old one:

- Open ground becomes trees when at least three neighbours are trees.
- Trees become a lumberyard when at least three neighbours are lumberyards.
- A lumberyard stays only if it has at least one lumberyard neighbour and at least one tree neighbour.

The resource value is trees × lumberyards.

- **Part 1:** the value after 10 minutes.
- **Part 2:** the value after a billion minutes. The area settles into a loop, so every whole grid is remembered, as a string, with the minute it appeared. When one comes round again, the gap is the loop's length, and a billion minutes lands on the grid the same distance into the loop. Here, from minute 478 the area repeats every 28 minutes.

The main checks the puzzle's example (`test.txt`: 1147 after 10 minutes) before printing the answers. The example dies out completely by minute 18.
