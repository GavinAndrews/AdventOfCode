---
algorithms: modular-arithmetic, brute-force, simulation
puzzle: A firewall's layers each have a scanner sweeping up and down its range, and a packet crossing the top row is caught at a layer whose scanner is at the top as it arrives. Part 1 sums depth × range over the layers that catch a packet sent at once; part 2 wants the shortest delay that gets through uncaught.
---

A scanner with range r sweeps down and back up, so it is at the top every 2(r − 1) picoseconds. The packet reaches depth d at picosecond delay + d. So the scanner there catches it exactly when (delay + d) is a multiple of 2(r − 1), and no scanner ever needs moving.

- **Part 1:** leaving at once, the sum of depth × range over the layers that catch the packet: 1,904. Depth 0 always catches it at delay 0, but costs nothing.
- **Part 2:** the shortest delay that no layer catches. The solution tests a million delays at a time with numpy, striking out the delays each layer catches. The first survivor is 3,833,504, found in under 4 seconds.

The original Kotlin (`Day13.kt`) simulates the scanners step by step. Its delay search re-runs the simulation without resetting the scanners, and its `main` only runs the example, so it can't give part 2. `day13.py` is a new solution using the formula above. Its main checks the puzzle's example (`test.txt`: 24 and 10) first.
