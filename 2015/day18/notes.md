---
algorithms: cellular-automaton, grid
puzzle: A 100 × 100 grid of lights animates by Conway's Game of Life rules. Part 1 counts the lights on after 100 steps; in part 2 the four corner lights are stuck on.
---

Written in Python with numpy: Conway's Game of Life on a 100 × 100 grid with dead edges.

1. A light on stays on with 2 or 3 neighbours on; a light off turns on with exactly 3.
2. Pad the grid with a ring of zeros and add up the 8 shifted copies, which gives every light's neighbour count in one array operation.
3. Part 2 switches the four corners on at the start and after every step.

- **Part 1:** 768 lights on after 100 steps.
- **Part 2:** with the corners stuck on, 781.

The puzzle's 6 × 6 example (4 lights after 4 steps, 17 after 5 with the corners stuck) is now in `test.txt`, and `day18.py` checks it. The page checks every one of the 100 steps against the rules.
