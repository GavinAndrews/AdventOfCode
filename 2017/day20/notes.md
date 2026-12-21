---
algorithms: simulation, 3d, hash-map, manhattan-geometry
puzzle: Particles in 3D each have a position, velocity and acceleration. Part 1 asks which stays closest to the origin in the long run; part 2 removes particles that collide and counts those left.
---

Each tick a particle's velocity gains its acceleration, then its position gains its velocity.

- **Part 1:** in the long run acceleration wins, since position grows like a·t²/2. So the particle that stays nearest the origin is the one with the smallest acceleration (Manhattan size). An assert checks there is only one smallest; a tie would need velocity to break it. Here particle 144 has |a| = 1 and every other particle at least 2. On the page it is the nearest particle from tick 345 on.
- **Part 2:** step all the particles, count positions with a `Counter`, and remove every particle sharing one. The solution stops after 1,000 ticks with no collision. In the input the last collision is on tick 39, leaving 477 particles.

The two examples test one part each: the second example's accelerations are all 0, so it has no part 1 answer. The solution used to run at module level. It now has `read_particles`, `part1` and `part2` functions (with a trace hook for the page), and the main checks both examples (`test.txt`: 0; `test2.txt`: 1) first.
