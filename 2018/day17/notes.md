---
algorithms: simulation, recursion, grid, flood-fill
puzzle: Water pours from a spring through sand around veins of clay, falling, spreading and filling basins. Part 1 counts every square the water reaches between the highest and lowest clay; part 2 only the water left at rest.
---

Water pours from a spring at x = 500 into a slice of sand with clay veins. Two functions call each other:

- **`fall`** runs straight down until the square below is clay or water at rest. Below the lowest clay, or onto water already flowing, the water is lost.
- **`scan`** spreads along the row both ways until it meets clay or a square with nothing under it, where it starts a new `fall`. If that fall fills up and comes to rest, the square has support after all and the spreading carries on. If clay stops it on both sides, the row becomes water at rest, and the `fall` that fed it rises a square and spreads again.

Every square is recorded as it gets wet, so each is dealt with once and the run takes a fraction of a second. The recursion only goes as deep as basins nest. Both answers count only rows between the highest and lowest clay.

- **Part 1:** every square the water reaches.
- **Part 2:** only the water at rest.

The main checks the puzzle's example (`test.txt`: 57 and 29) first.
