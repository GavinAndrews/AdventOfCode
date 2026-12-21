---
algorithms: grid, sets, number-theory
puzzle: Antennas on the same frequency create antinodes in line with each pair. Part 1 counts the antinodes at twice the distance from one antenna; part 2 every position in line with a pair.
---

For each pair of antennas on the same frequency, the antinodes are the points in line with them, the same distance again beyond each one. They go in a set to count.

Part 2 takes every grid point in line with a pair: step by the difference vector in both directions until the step leaves the map.
