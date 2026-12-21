---
algorithms: cellular-automaton, sets, bit-manipulation
puzzle: Herds of sea cucumbers move east and south on a wrapping grid, each moving only into an empty space. The single part wants the first step on which nothing moves.
---

Two herds move in turn: first all the east-facing sea cucumbers that have room, then all the south-facing ones, wrapping at the edges. Each herd's moves are decided from the map before any of them move. Count the steps until no sea cucumber moves.

**As a circuit:** `verilog/` solves the same puzzle in hardware. Each row is two 139-bit registers, one for each herd, and a whole step is bitwise logic done in one clock cycle: east movers are `E & (empty rotated by one)`, and the south herd then looks at the rows below after the east moves. The testbench clocks it until nothing moves; Questa gives 58 for the example and 492 for my input, in 492 cycles. `model.py` mirrors the circuit bit for bit in Python, and `make_mem.py` turns a map into the `$readmemb` files (which stay out of the repo). For comparison, `cpu_naive.c` (cell by cell) and `cpu_bits.c` (the same row-as-bits logic, 64 cells per instruction) run the 492 steps in about 55 ms and 1.4 ms on an i5-6600K, against 1.5 s for the Python; the FPGA design would take 4.9 µs at 100 MHz.
