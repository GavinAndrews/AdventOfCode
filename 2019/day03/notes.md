---
algorithms: grid, hash-map, manhattan-geometry
puzzle: Two wires run across a grid from a central port, each as a list of moves. Part 1 wants the crossing nearest the port by Manhattan distance; part 2 the crossing reached in the fewest combined steps.
---

Two wires run from the central port, each a list of moves like `R75` or `D30`.

- **Both parts:** walk each wire one square at a time, counting steps. Record every square in a dictionary with each wire's visits and step counts. Squares that both wires visit are the crossings.
- **Part 1:** the crossing nearest the port by Manhattan distance, |x| + |y|.
- **Part 2:** the crossing the wires reach in the fewest combined steps. For each wire, `compute()` takes its fewest steps to the square, so a wire that loops back over a square counts its first visit.

The input's wires are about 155,000 squares long each, and cross 56 times. The main now checks the puzzle's three examples (`test.txt` to `test3.txt`) before the input; the debug print of the winning point is commented out.
