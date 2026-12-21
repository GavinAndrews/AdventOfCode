---
algorithms: bit-manipulation, brute-force
puzzle: A diagnostic report of binary numbers. Part 1 builds gamma and epsilon from the commonest and rarest bit of each column; part 2 filters the numbers bit by bit down to the oxygen and CO₂ ratings.
---

Part 1: gamma takes the most common bit in each column, and epsilon is its complement.

Part 2 filters the numbers bit by bit: keep those matching the most (or least) common bit in the current column, until one remains. Do that once for the oxygen rating and once for the CO2 rating.
