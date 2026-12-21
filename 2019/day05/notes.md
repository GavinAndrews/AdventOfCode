---
algorithms: intcode, virtual-machine
puzzle: The Intcode computer gains input, output, comparisons, jumps and parameter modes. The TEST diagnostic program outputs a code for the air conditioner (part 1, input 1) and for the thermal radiators (part 2, input 5).
---

Day 5 adds input and output, two jumps, two comparisons and **parameter modes** to the Intcode computer. An instruction's last two digits are the opcode. The digits above them give each parameter's mode, right to left: 0 means the parameter is an address (position mode), 1 that it is the value itself (immediate mode). `get_modes` reverses the digits to read them off. Each opcode is a small `Instruction` class, and `run_program` looks the opcode up in a table.

- **Part 1:** the TEST diagnostic program, given 1 (the air conditioner), checks each instruction. It outputs 0 for each one that works, then the diagnostic code: 62 steps.
- **Part 2:** given 5 (the thermal radiator), it uses the jumps and comparisons too: 163 steps.

The answer is the last output, so the `Machine` now records every output (`append_to_outputs`), and `part()` returns the last one. The visualisation steps through the solution's own interpreter, one instruction at a time, showing the word decoded into opcode and modes and what each parameter means. It covers the puzzle's mode, comparison and jump examples, the larger 999/1000/1001 example with inputs 7, 8 and 9, and both TEST runs.
