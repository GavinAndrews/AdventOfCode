---
algorithms: virtual-machine, cycle-detection, brute-force
---

A three-instruction machine: `acc`, `jmp` and `nop`. The solution builds it in the style of its Intcode machine from 2019, with an instruction class per opcode and a table from opcode to instruction.

**Part 1:** the machine records each instruction pointer in a set as it executes. The first time one repeats, the program is looping, and the answer is the accumulator.

**Part 2:** exactly one `jmp` or `nop` is corrupt. The solution flips each in turn, on a deep copy of the program, and runs it. The run that steps exactly one past the last instruction (an overrun) is the fix, and its accumulator is the answer. That tries at most a few hundred runs of a few hundred steps each. A faster method works backwards from the end to find the instructions that can reach it, but the brute force is instant.
