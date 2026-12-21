---
algorithms: modular-arithmetic, chinese-remainder
puzzle: Robots move in straight lines around a wrapping 101 × 103 room. Part 1 multiplies the robots in each quadrant after 100 seconds; part 2 wants the first second when they draw a Christmas tree.
---

After `t` seconds a robot is at `((px + t*vx) mod W, (py + t*vy) mod H)`. Part 1 counts robots per quadrant at `t = 100`.

The tree in part 2 is a tight cluster, so at that moment the spread of the x positions is unusually small, and so is the spread of the y positions.

- x repeats every `W` seconds, so find the time below `W` with the least x variance.
- y repeats every `H` seconds, so find the time below `H` with the least y variance.
- `W` and `H` are prime, so the Chinese remainder theorem combines the two times into the one second that matches both.
