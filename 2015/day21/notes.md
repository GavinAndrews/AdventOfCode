---
algorithms: brute-force
puzzle: You fight a boss in a simple role-playing game after buying one weapon, optional armour and up to two rings from a shop. Part 1 asks for the least gold that still wins the fight; part 2 for the most gold that still loses.
---

Written in Python. One weapon, at most one suit of armour and up to two different rings give 5 × 6 × 22 = 660 loadouts, few enough to try them all.

1. A loadout's items add up to a cost, a damage and an armour score.
2. A fight needs no playing out. Each hit does max(1, damage − armour), so you need ⌈boss hp ÷ your hit⌉ hits and the boss needs ⌈100 ÷ its hit⌉. You strike first, so you win if you need no more hits than the boss does.

- **Part 1:** the cheapest win costs 121 gold (Longsword, Chainmail and Damage +2).
- **Part 2:** the dearest loss costs 201 gold.

Only damage and armour matter, so the page draws every loadout on a damage × armour grid. The winning squares form a staircase. `day21.py` now checks the puzzle's example fight and the loadout count.
