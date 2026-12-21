---
algorithms: grid, shoelace-pick, simulation
puzzle: A grid of pipes holds one loop through the start tile S. Part 1 wants the furthest point along the loop; part 2 counts the tiles enclosed by it.
---

S hides a pipe: it must join the two neighbours whose pipes open back towards it, which fixes what S is. From there the loop is a plain walk, since every tile has exactly two openings. Leave by the side you didn't come in by until you are back at S.

**Part 1:** the farthest point either way round is half the loop's length.

**Part 2:** counts the tiles inside the loop. The loop's tile centres are the corners of a simple polygon. The shoelace formula gives its area `A`, and Pick's theorem, `A = I + B/2 - 1` with `B` the loop's tiles, gives the inside count `I = A - B/2 + 1`. Squeezing between pipes needs no special handling.

The puzzle's three part 2 examples are now `test4.txt` to `test6.txt` (4, 8 and 10 tiles). `test3.txt` holds Day 8's example. The visualisation finds the inside tiles a second way, by crossing the loop along each row.
