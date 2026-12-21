---
algorithms: virtual-machine, reverse-engineering
puzzle: A program in assembunny, a tiny language with four instructions over registers a to d. Part 1 runs it and reads register a; part 2 does the same with c starting at 1.
---

Written in Kotlin: an interpreter for assembunny, with one class per instruction (`cpy`, `inc`, `dec`, `jnz`), run until the program counter leaves the program.

- **Part 1:** a = 318,007, after about 950,000 steps.
- **Part 2:** with c = 1 at the start, a = 9,227,661, after about 27.7 million steps.

The program computes Fibonacci numbers. Its outer loop runs d times (26, or 33 when c = 1). Each pass sets a to a + b and b to the old a by counting b down to 0 one `inc` at a time. Then 14 × 14 = 196 is added. So the answers are F(28) + 196 and F(35) + 196. The interpreter doesn't need to know any of this: 27 million steps is fast enough.

`Day12Test.kt` checks both answers. The puzzle's example (a ends at 42) is now in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the interpreter in Python, and checks the example, both answers and the Fibonacci reading.
