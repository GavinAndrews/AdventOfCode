---
algorithms: hex-grid, simulation
puzzle: A child process wandered across a hex grid in six directions. Part 1 wants the fewest steps from the start to where it ended; part 2 the furthest it ever got.
---

The hex grid uses cube coordinates: three numbers x, y, z with x + y + z = 0, where each of the six directions adds 1 to one coordinate and takes 1 from another. The distance from the origin is then max(|x|, |y|, |z|), so no path-finding is needed.

- **Part 1:** walk all the moves; the child process ends 808 steps away.
- **Part 2:** the largest distance seen along the way: 1,556, at step 6,877 of 8,223. The path curls out in a spiral, then doubles back.

The solution used to run at module level. It now has `read_moves` and `walk` functions (with a trace hook for the page), and the main checks the puzzle's four examples (`test.txt`–`test4.txt`: 3, 0, 2, 3) first.
