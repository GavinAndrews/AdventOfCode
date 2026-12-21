---
algorithms: number-theory, brute-force
puzzle: Infinitely many elves deliver presents along an infinite street: elf n visits every nth house and leaves 10 × n presents. Part 1 asks for the first house to receive at least a target number; in part 2 each elf stops after 50 houses but leaves 11 × n.
---

Written in Python. Elf n visits every nth house with 10n presents, so house h gets 10 × (the sum of h's divisors).

1. House h gets at least 10h from elf h alone, so the answer is no further than house target ÷ 10. That bounds a sieve.
2. Every elf adds its presents to all of its houses at once, with a numpy slice `presents[elf::elf]`. Then the first house at or over the target is the answer.
3. Part 2 stops each elf after 50 houses, `presents[elf:50 * elf + 1:elf]`, with 11n presents each.

- **Part 1:** house 776,160 = 2⁵ × 3² × 5 × 7² × 11.
- **Part 2:** house 786,240 = 2⁶ × 3³ × 5 × 7 × 13.

Both are highly composite-looking numbers: records for the divisor sum come from numbers with many small prime factors. The page plots presents along the street with each record-breaking house. `day20.py` now checks the puzzle's example (houses 1–9).
