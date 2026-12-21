---
algorithms: grid, bit-manipulation, simulation
puzzle: A 1000 × 1000 grid of lights follows instructions that turn on, turn off or toggle rectangles. Part 1 counts the lights left on; in part 2 the same instructions raise and lower each light's brightness instead, and the total brightness is wanted.
---

Written in Python, replaying 300 rectangle instructions on a 1000 × 1000 grid.

1. **Part 1:** each row of lights is one Python integer used as a bit set, bit x for light x. A rectangle's columns are then one mask, and turn on, turn off and toggle are `|=`, `&= ~` and `^=` on each of its rows, with no loop over single lights. Counting set bits gives 377,891 lights on.
2. **Part 2:** bits can't hold a brightness, so each row is a list of numbers, and each rectangle's slice of a row is rewritten with a list comprehension: total brightness 14,110,788. It takes a couple of seconds.

`day06.py` now checks the puzzle's examples for both parts.
