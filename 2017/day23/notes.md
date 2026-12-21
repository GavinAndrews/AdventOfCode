---
algorithms: virtual-machine, reverse-engineering, number-theory
puzzle: A coprocessor runs a short assembly program with registers a to h. Part 1 counts the mul instructions executed; part 2 starts with a = 1 and wants the final h, which would take far too long to run.
---

- **Part 1:** run the program (`set`, `sub`, `mul`, `jnz`) with a = 0 and count the `mul`s. With a = 0, b is 81 and only that one number is tested: the d and e loops each run 79 times, so `mul` runs 79² = 6,241 times.
- **Part 2:** with a = 1 the setup moves b to 108,100 and c to 125,100, and the outer loop steps b by 17. For each b the program tries every pair d, e < b and clears f when d × e = b, and h counts the numbers where f was cleared: the composites. Running it would take about 14 × 10¹² `mul`s. So the solution runs only the setup, up to the first `set f 1`, to read b and c, takes the step from the `sub b -17` line, and counts composites with `sympy.isprime`: 909 of the 1,001 numbers.

The puzzle has no example program, so the page uses only the real input and stays out of the site. The solution used to run at module level. It now has `read_program`, `run` (with optional per-line counts), `candidates` and `part2` functions.
