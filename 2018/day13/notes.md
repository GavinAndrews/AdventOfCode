---
algorithms: simulation, grid, sorting
puzzle: Carts run on a track of straights, curves and intersections, turning left, straight, then right at intersections in turn. Part 1 wants the first crash; part 2 removes crashed carts and wants where the last cart ends up.
---

Carts run on a track of straights, curves (`/` and `\`) and intersections (`+`). At intersections each cart turns left, then goes straight, then turns right, and repeats. Each tick, the carts move one at a time in reading order, and a cart that moves onto another crashes, along with that cart.

Each cart's position and heading are complex numbers, with y growing downwards. Turning left multiplies the heading by −i and turning right by i. A curve swaps the heading's two parts: `/` sends (dx, dy) to (−dy, −dx), and `\` sends it to (dy, dx). Cart symbols are replaced by the track under them when the map is read.

- **Part 1:** the location of the first crash.
- **Part 2:** crashed carts leave the track at once, and a cart hit earlier in the tick does not move. Where is the last cart when its tick ends? Here that takes 11,241 ticks and 8 crashes.

`run` returns both answers and can record a trace for the page. The main checks both examples (`test.txt`: 7,3; `test2.txt`: 6,4).
