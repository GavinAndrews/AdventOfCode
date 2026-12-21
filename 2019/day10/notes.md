---
algorithms: grid, number-theory, sorting
puzzle: A map of asteroids, one of which hosts a monitoring station. Part 1 finds the asteroid that sees the most others; part 2 sweeps a laser clockwise from the station and wants the 200th asteroid destroyed.
---

Each `#` in the map is an asteroid.

- **Part 1:** one asteroid sees another unless a third lies exactly on the line between them. The grid points on that line are the whole multiples of one small step: the offset divided by the gcd of its two parts. Count what each asteroid sees; the best place for the station sees 276.
- **Part 2:** a laser on the station starts pointing up and turns clockwise. Each asteroid gets an angle measured from straight up, with `atan2`. The loop repeatedly finds the next angle clockwise from the last shot, never the same angle twice in a row, and vaporises the nearest asteroid at that angle. When only one direction is left, it goes round again. The 200th is at (13, 21), so the answer is 1321.

Three fixes:
- **Sight lines:** `sightlines.py` steps along each line by the gcd of its offsets, which is exact: no floating-point angle comparisons.
- **Part 2's result:** `part2()` printed each shot and returned nothing, and the main only ran an example. It now returns the order, and the main checks the examples and then prints both parts.
- **Imports:** the `src.day10` imports, left from an older layout, are now local.

All six tests in `day10Test.py` pass. The page covers all six puzzle maps (`test.txt` to `test6.txt`).
