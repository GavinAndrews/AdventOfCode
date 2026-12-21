---
algorithms: virtual-machine, simulation
puzzle: A CPU with one register runs noop and addx, and its value drives a sprite on a CRT. Part 1 sums signal strengths at given cycles; part 2 reads the letters the CRT draws.
---

A tiny CPU with `noop` and `addx`. A callback each cycle records the X register. Part 1 adds the signal strength at cycles 20, 60, and so on. Part 2 draws a pixel wherever the 3-wide sprite covers the beam's column, and the 40x6 screen spells eight capital letters.
