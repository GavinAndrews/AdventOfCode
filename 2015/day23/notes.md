---
algorithms: virtual-machine, reverse-engineering
puzzle: A tiny computer has two registers and six instructions, including conditional jumps. Part 1 asks for register b when the program finishes; part 2 runs it again with a starting at 1.
---

Written in Python: an interpreter for the six instructions. `jio` means jump if one, not jump if odd, which is the puzzle's trap.

- **Part 1:** b = 170.
- **Part 2:** starting with a = 1, b = 247.

The program's first line, `jio a, +16`, picks one of two blocks of `inc` and `tpl` lines, which build a starting number in a: 4,591 for part 1, 113,383 for part 2. The rest is a loop that applies the Collatz rule (halve if even, else 3a + 1) until a is 1, counting the steps in b. The interpreter needs none of this: the loop runs only a few hundred times.

The puzzle's example (a ends at 2) is now in `test.txt`, and `day23.py` checks it.
