---
algorithms: grid, hash-map, simulation
puzzle: Santa moves house to house on an endless grid following arrows (^ v < >), leaving a present at every house he reaches. Part 1 counts the houses that get at least one present; in part 2 Santa and Robo-Santa take alternate arrows from the same start.
---

Written in Kotlin. Each sleigh walks its share of the moves (every move for part 1, alternate moves for part 2), and a map keyed by `Position` counts the visits to every house, the start included.

- **Part 1:** Santa alone leaves presents at 2,572 houses.
- **Part 2:** with Robo-Santa taking every other move, 2,631.

`Day3Test.kt` checks the puzzle's three part 1 examples and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the walk in Python, and checks the same examples, the three part 2 examples and both answers.
