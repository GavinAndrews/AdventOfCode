---
algorithms: simulation, hash-map
puzzle: A memory game: after the starting numbers, each number said is 0 if the last was new, or how long ago it was last said. Part 1 wants the 2020th number; part 2 the 30,000,000th.
---

This is the Van Eck sequence. After the starting numbers, each turn says 0 if the last number was new, and otherwise how many turns ago it was last said. The sequence never settles into a cycle, so there is no shortcut: the solution plays every turn. Two dictionaries record each number's last turn and the turn before that, so each turn is a couple of lookups.

Part 1 stops at turn 2,020 and part 2 at 30,000,000. Part 2 takes Python a while, and a preallocated list or array indexed by number would be several times faster than the dictionaries.
