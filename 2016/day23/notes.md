---
algorithms: virtual-machine, reverse-engineering, simulation
puzzle: Assembunny gains tgl x, which rewrites the instruction x lines away (inc ↔ dec, jnz ↔ cpy, and so on). Part 1 runs the safe's program with a = 7 and part 2 with a = 12, both wanting the final a; run step by step, part 2 takes billions of steps.
---

Assembunny again (from day 12), now with `tgl x`, which rewrites the instruction x lines away: inc ↔ dec, jnz ↔ cpy, and any other one-argument instruction becomes inc. An instruction that toggling has made invalid, such as a cpy into a number, is skipped.

Run one step at a time, the program builds a up by single increments, so part 2 would take billions of steps. The solution spots the nested-loop pattern `cpy b c / inc a / dec c / jnz c -2 / dec d / jnz d -5`, which adds b × d to a, and does the multiplication in one go. It checks the program as it currently stands, so a toggled line can't fool it. With the shortcut, part 1 runs in 94 steps and part 2 in 259.

- **Part 1:** a = 7 leaves 13,685 in a.
- **Part 2:** a = 12 leaves 479,010,245.

Both are a! plus 95 × 91 = 8,645. The program computes the factorial first; then toggling turns its last lines into a second multiplication, of the constants on lines 19 and 20.

The solution used to run at module level. It now has `read_program` and `run` functions (with a trace hook for the page), and the main checks the puzzle's example (`test.txt`, which leaves 3 in a) first.
