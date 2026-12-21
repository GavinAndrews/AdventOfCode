---
algorithms: memoisation, dynamic-programming, counting-not-listing
puzzle: Two players move pawns round a circular track of ten spaces by dice rolls, scoring the space they land on. Part 1 plays to 1000 with a deterministic 100-sided die; part 2 plays to 21 with a three-sided Dirac die that splits the universe on every roll, and counts the universes the better player wins in.
---

Part 1 plays the practice game with the deterministic die.

In part 2, each turn splits the universe 27 ways, but there are only 7 distinct totals of three rolls, each with a count. `wins(mover, other)`, memoised on the two players' positions and scores, returns how many universes each player wins. It covers all 44,100 states once.
