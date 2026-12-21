---
algorithms: simulation, cycle-detection, parsing
puzzle: Sixteen programs, a to p, dance by spins, exchanges of positions and swaps of named partners. Part 1 wants the order after one dance; part 2 after a billion dances.
---

The dance is 10,000 moves: spin (`sX`, the last X programs move to the front), exchange (`xA/B`, swap two positions) and partner (`pA/B`, swap two named programs).

- **Part 1:** run the moves once on `abcdefghijklmnop`: kgdchlfniambejop.
- **Part 2:** a billion dances. The dance always does the same thing to the same order, so the orders repeat. The solution dances until the starting order comes back, after 42 dances here. A billion mod 42 is 34, so the answer is the order after 34 dances: fjpmholcibdgeakn.

The partner moves depend on names, not positions, so the dance is not a fixed permutation of positions. Waiting for the start to come round again works anyway.

The solution used to run at module level. It now has `read_moves`, `dance`, `orders` and `part2` functions, and the main checks the puzzle's example (`test.txt` on `abcde`: baedc, then ceadb after two dances) first.
