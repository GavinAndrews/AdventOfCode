---
algorithms: virtual-machine, cycle-detection, reverse-engineering, brute-force
puzzle: An assembunny program should send the clock signal 0, 1, 0, 1, ... for ever. The single part wants the lowest positive starting value of register a that makes it do so.
---

`Day25.kt` is an assembunny interpreter with `out` added. As left it runs `bonus.txt` (a program that prints text), not the puzzle input, and the line that sets `a` to 175 is commented out, so it doesn't search for the answer. `day25.py` is a new solution that does.

- **Part 1:** try a = 1, 2, 3, ... and run the program, checking each output against 0, 1, 0, 1, ... The first wrong one ends the run. A run can't go on forever, so `signal` proves it instead. At each output it records the whole state (program counter, registers, and the output count's parity). If that state comes round again, the program is in a loop that repeats the same alternating signal forever. The first a to pass is **175**, found in about 2 seconds.

Reading the program explains it. The first lines set d = a + 7 × 365 = a + 2,555. The rest halves d over and over and sends each remainder, so the signal is d's bits, lowest first, on repeat. It alternates only if d is 101010101010 in binary, which is 2,730, the smallest such number past 2,555. So a = 2,730 − 2,555 = 175. Only odd starting values of d fail at once (their first bit is 1); the chart of how far each a gets shows the binary structure.

There is no Day 25 part 2: it is the free 50th star.
