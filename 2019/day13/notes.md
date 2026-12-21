---
algorithms: intcode, simulation
puzzle: An Intcode arcade cabinet draws a breakout game as (x, y, tile) triples. Part 1 counts the blocks on the screen; part 2 plays the game to the end and wants the final score.
---

The Intcode program is an arcade cabinet. Its output comes in threes, (x, y, tile): 0 empty, 1 wall, 2 block, 3 paddle, 4 ball. A triple starting −1, 0 gives the score instead.

- **Part 1:** run it once and count the block tiles: 380.
- **Part 2:** put in a free coin (address 0 set to 2) and play. Each time the cabinet asks for the joystick, move the paddle towards the ball's x (1, −1 or 0), so it is always under the ball and never misses. The score once the last block breaks is the answer.

The game is drawn in a `graphics` window as it plays; the import is optional now. `test.py` is a separate `asciimatics` hello-world, an experiment with drawing in the terminal instead. The visualisation's build replays the game with the solution's `Machine`: 5,494 joystick frames, recording the ball, the paddle, the score and the blocks broken in each.
