---
algorithms: simulation, cycle-detection, lcm-of-cycles
puzzle: Four moons pull on one another, changing velocity and then position each step. Part 1 wants the total energy after 1000 steps; part 2 the number of steps until the system first returns to a past state.
---

Four moons pull on each other. Each step, every pair's velocities change by one towards each other on each axis, then every moon moves by its velocity.

- **Part 1:** simulate 1,000 steps and add up the moons' energies. Each is the potential energy, |x|+|y|+|z|, times the kinetic energy, the same sum for velocity.
- **Part 2:** when does the system first repeat a past state? That takes about 4.7 × 10¹⁴ steps, far too many to simulate. But x, y and z never affect each other, so each axis has its own cycle. The step is reversible, so the first state to come round again is the start. The solution notes when each axis's positions and velocities are back to how they began: x every 167,624 steps, y every 231,614, z every 96,236. The answer is their lowest common multiple.

The moons used to be typed into the code, so it was held back from the site. `solve()` now reads them from a file and returns both parts. The velocity check also had a slip: it compared moons 2–4 with moon 1's velocity. It made no difference here, because every velocity is 0 when a cycle closes. `test.txt` and `test2.txt` are the puzzle's two examples; the solution asserts both before running the input.
