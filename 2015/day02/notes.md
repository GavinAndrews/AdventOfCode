---
algorithms: parsing
puzzle: Each present is a box given as length × width × height. Part 1 totals the wrapping paper: each box's surface area plus a spare piece the size of its smallest face. Part 2 totals the ribbon: each box's smallest perimeter plus a bow as long as its volume.
---

Written in Kotlin. Each present is a `Prism`, and sorting its three sides puts the two smallest first.

- **Part 1:** paper is the surface, 2lw + 2wh + 2hl, plus the smallest side: 1,606,483 square feet in all.
- **Part 2:** ribbon is the smallest perimeter, twice the two smallest sides, plus a bow as long as the volume: 3,842,356 feet.

`Day2Test.kt` checks the puzzle's two examples together (`test.txt`: 101 and 48) and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the sums in Python, and checks each example on its own as well as the same totals.
