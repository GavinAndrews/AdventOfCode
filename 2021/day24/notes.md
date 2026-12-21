---
algorithms: reverse-engineering, input-structure
puzzle: The ALU program MONAD checks 14-digit model numbers. Part 1 wants the largest number it accepts, part 2 the smallest.
---

MONAD is 14 near-identical blocks, one per digit. Each block either pushes a digit plus a constant onto a base-26 stack held in `z`, or must pop with a matching digit. Seven pushes paired with seven pops give seven rules of the form `digit j = digit i + d`.

The largest model number maximises each pair, and the smallest minimises it. The answer is checked by running the real ALU program.
