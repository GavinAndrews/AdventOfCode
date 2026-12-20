---
algorithms: memoisation, dynamic-programming, counting-not-listing
---

Part 1 plays the practice game with the deterministic die.

In part 2, each turn splits the universe 27 ways, but there are only 7 distinct totals of three rolls, each with a count. `wins(mover, other)`, memoised on the two players' positions and scores, returns how many universes each player wins. It covers all 44,100 states once.
