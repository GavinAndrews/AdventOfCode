---
algorithms: cellular-automaton, grid, simulation
puzzle: Seats in a waiting area fill and empty by rules on the occupied seats around them, until nothing changes. Part 1 looks at the eight adjacent seats; part 2 at the first seat visible in each direction; both count the occupied seats.
---

The seats form a cellular automaton. Each round, an empty seat with no occupied neighbours fills, and an occupied seat with too many occupied neighbours empties. The grid is kept as a flat list, and each round writes into a copy until a round changes nothing.

- **Part 1:** counts the 8 adjacent seats and empties a seat at 4.
- **Part 2:** looks along each of the 8 directions to the first seat it can see, and empties at 5. Those visible neighbours never change, so `get_neighbours` works them out once per seat and caches them in `part_map`.

The occupied count swings up and down for a while before it settles: 69 rounds for part 1 on the input, 83 for part 2. The script as committed runs only part 2.
