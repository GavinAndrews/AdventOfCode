---
algorithms: virtual-machine, constraint-propagation, sets
puzzle: A device has sixteen opcodes on four registers, but which number is which is unknown; samples show registers before and after one instruction. Part 1 counts the samples that fit three or more opcodes; part 2 works out the numbering and runs the test program.
---

Sixteen opcodes act on four registers. Each is one of eight operations (add, multiply, and, or, set, greater-than, equals), with A and B read either as registers or as values: the `r` and `i` in `addr` and `addi`. The solution builds all sixteen from a table of operation and modes instead of writing each one out. Each sample gives the registers before, an instruction with an unknown opcode number, and the registers after.

- **Part 1:** try all sixteen on every sample and count the samples that three or more of them fit. Here it's 560 of 811.
- **Part 2:** each opcode number keeps only the instructions that fit all of its samples. Then, in rounds, a number with a single candidate left is settled, and that instruction is struck from the others. All sixteen are known after nine rounds here. Then the test program runs, and register 0 holds the answer.

The main checks the puzzle's example sample (`test.txt`: it fits addi, mulr and seti) first.
