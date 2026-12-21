---
algorithms: reverse-engineering, virtual-machine, cycle-detection, bit-manipulation, input-structure
puzzle: A short program on Day 16's device halts when register 0 equals a value its loop computes. Part 1 wants the value of register 0 that halts it soonest; part 2 the one that halts it latest.
---

The activation system is Elfcode, the six-register machine from Days 16 and 19. Only one line reads register 0: an `eqrr` that halts the program when register 0 equals a value the outer loop has just computed.

The solution doesn't run the Elfcode. It reverse-engineers the loop into Python:

- Start each round with `a = c | 65536` and set `c` to the input's magic number (line 8's `seti`).
- Then fold in `a`'s bytes one at a time: `c = ((c + (a & 255)) & 0xFFFFFF) * 65899 & 0xFFFFFF`.
- When `a` drops below 256, the round's `c` is the value checked against register 0.

- **Part 1:** the first candidate. Register 0 set to it halts the program after the fewest instructions.
- **Part 2:** the candidates eventually repeat, and from then on the program would never meet a new one. So the last new candidate before the first repeat halts after the most instructions. There are 10,321 candidates; the repeat starts again from number 6,024.

The page's build runs the real Elfcode with part 1's answer to show it halts, after 1,848 instructions, and counts how often each line runs. The puzzle gives no example program, so the page uses only the input. It stays in the repo and is held back from the site.
