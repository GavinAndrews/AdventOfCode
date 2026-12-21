---
algorithms: virtual-machine, reverse-engineering, bit-manipulation
puzzle: A 3-bit computer runs a program and prints its output. Part 1 runs it; part 2 finds the lowest starting value of register A that makes it print its own program.
---

Part 1 is a small 3-bit computer: 8 opcodes, with combo operands that may name registers.

Part 2 needs the starting `A` that makes the program print itself. The program is one loop: it prints a digit worked out from the low bits of `A`, shifts `A` right by 3, and repeats. So the last digit printed depends only on `A`'s top 3 bits, the one before on the top 6, and so on.

Build `A` three bits at a time from the top. Keep every candidate that prints the last `k` digits, extend each by 0 to 7, and keep those that print `k + 1`. The smallest survivor is the answer.
