---
algorithms: intcode, virtual-machine, recursion
puzzle: The Intcode computer gains relative mode and large memory. The BOOST program outputs a keycode in test mode (part 1) and the distress signal's coordinates in sensor boost mode (part 2).
---

Day 9 finishes the Intcode computer:
- **Relative mode:** a third parameter mode, where the address is the parameter plus a *relative base*. Opcode 9 adjusts the base.
- **Memory:** it grows past the end of the program on demand; `safe_read` and `safe_write` extend it with zeros.
- **Numbers:** they can be very large, which Python's integers handle for free.

The BOOST program checks every instruction in test mode (input 1) and outputs a keycode: part 1. In sensor boost mode (input 2) it computes the coordinates: part 2, after 371,206 instructions. The trace in the visualisation shows how: the relative base moves up and down just past the program, as a stack pointer for a deeply recursive calculation. Only 35 addresses are ever executed.

The puzzle's three test programs (a quine, a 16-digit multiply, a large number) are in `day09Test.py` and on the page. The trace wraps each instruction's `execute()` and the machine's `safe_read`/`safe_write`, so the solution itself is unchanged. The BOOST runs appear only on the local page, because their trace gives away which opcode sits at which address of the program.
