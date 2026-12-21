---
algorithms: networkx, memoisation, linear-algebra
puzzle: Locations are given by fixed coordinates, offsets from other locations, or midpoints between two. Part 1 wants the coordinates of the SHOVEL; part 2, with more instructions to work out, those of the X that marks the barrel.
---

Each instruction places a location relative to others: an offset from one, or the midpoint of two. A networkx digraph links each location to the locations it needs, and a location may be described by several lines or by none.

Part 1 works backwards from the wanted location with a memoised recursive `find`, trying each of its descriptions until one has all its inputs.

In part 2 the wanted location `X` is never described: it only appears in other locations' descriptions, and rearranging one instruction at a time doesn't reach it. Every instruction becomes a linear equation in the locations' coordinates. Exact `Fraction` elimination over all of them together pins down `X`.
