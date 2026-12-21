---
algorithms: virtual-machine, reverse-engineering, number-theory, input-structure
puzzle: Day 16's device runs a program with one register bound to the instruction pointer, so writing it is a jump. Part 1 wants register 0 when it halts; part 2 starts register 0 at 1, which makes the run take years.
---

Day 16's sixteen opcodes again, built from a table of operation and modes, with one register bound to the instruction pointer: before each instruction the pointer is copied into it, and afterwards copied back and incremented, so writing that register is a jump.

- **Part 1:** run the program. It jumps to a setup block at the end that builds a number *n* (914 here), jumps back to instruction 1, and sums *n*'s divisors with two nested loops over 1…*n*. That takes 6,686,836 instructions.
- **Part 2:** register 0 starts at 1, which makes the setup build a far bigger *n* (10,551,314). At about 8 instructions for each of the *n*² pairs, the run would take years. So the solution runs only the setup, stopping when the pointer comes back to instruction 1, takes *n* as the largest register, and sums its divisors directly, pairing each divisor up to √*n* with its partner.

The main checks the puzzle's example (`test.txt`: it halts with registers 6, 5, 6, 0, 0, 9), and checks that the shortcut gives part 1's answer too.
