---
algorithms: simulation, permutations, brute-force
puzzle: A password is scrambled by a list of operations: swapping positions or letters, rotating, rotating by a letter's position, reversing a span and moving a letter. Part 1 scrambles abcdefgh; part 2 wants the password that scrambles to fbgdceah.
---

The password is a list of letters, and each operation acts on it: swapping two positions or two letters, rotating left or right, rotating right by a letter's position (1 + its index, plus 1 more if the index was at least 4), reversing a span, or moving a letter to another position.

- **Part 1:** scramble `abcdefgh` with the 100 operations: `gbhcefad`.
- **Part 2:** find the password that scrambles to `fbgdceah`. Each operation could be undone in reverse order, but the letter-based rotation is awkward to invert. There are only 8! = 40,320 possible passwords, though, so the solution scrambles every one and keeps the single one that comes out right: `gahedfcb`.

The solution used to run at module level. It now has `read_steps`, `scramble` (with a trace hook for the page) and `part2` functions. The main checks the puzzle's example (`test.txt`: `abcde` scrambles to `decab`) first.
