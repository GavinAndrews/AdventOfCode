---
algorithms: intcode, simulation, grid
puzzle: An Intcode robot paints hull panels, reading each panel's colour and answering with a colour and a turn. Part 1 counts the panels painted at least once; part 2 starts on a white panel and paints a registration identifier.
---

The Intcode program is a hull-painting robot. At each step it reads the colour of the panel under it (0 black, 1 white). It outputs the colour to paint the panel and a turn (0 left, 1 right), then steps forward one panel.

- **Part 1:** start on a black panel, and count the different panels painted at least once: 2,392 out of 9,790 paints.
- **Part 2:** start on a white panel instead. The robot takes a tidy path of 248 steps and paints the registration identifier, EGBHLEUE.

The solution used to run part 2 only: it always started on white and printed a fixed window of the hull. `part()` now takes the starting colour, so it answers part 1 as well. `render()` trims the drawing to the painted panels. The Machine's debug prints are commented out. `day11Test.py` used to be a copy of Day 9's Intcode tests; it now checks Day 11's own answers: 2,392 panels, and a six-row drawing of 248 paints.
