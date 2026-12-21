---
algorithms: intcode, sliding-window
puzzle: An Intcode drone reports whether a point is in a tractor beam. Part 1 counts the points affected in the 50 × 50 area nearest the emitter; part 2 finds the closest 100 × 100 square that fits inside the beam.
---

The drone program takes a point (x, y) and outputs 1 if the tractor beam pulls there. Each query is a fresh run of the Intcode.

- **Part 1:** ask about every point of the 50×50 square nearest the emitter and count the 1s: 2,500 runs.
- **Part 2:** find the closest 100×100 square that fits inside the beam. The beam is a wedge, an unbroken run of points in each row, and both edges only move right as y grows. So walk down the beam's left edge, stepping x right until (x, y) is in the beam. The square with its bottom-left corner there fits exactly when the top-right corner, (x + 99, y − 99), is in the beam too: the rows in between are wider. The first row where it fits gives the answer, x·10000 + (y − 99). Here that is 1,897 runs.

Near the emitter some rows have no beam at all, so the left-edge search gives up on a row when x passes 10·(y + 1).

`part1()` draws the 50×50 corner in a `graphics` window. That package is optional: the import is skipped when it isn't installed. The edge walk asks the program itself rather than relying on a formula for the beam. `disassembler.py` and `disassembly.txt` are kept.
