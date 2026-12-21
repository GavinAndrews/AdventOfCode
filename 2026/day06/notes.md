---
algorithms: networkx, bfs, manhattan-geometry
puzzle: A tangled square grid of airfield lights is described by which lights connect to which. Part 1 wants the ID of the light in the middle of the grid; part 2 fixes three lights at given coordinates and wants where light 2026 is.
---

The wiring is a square grid of lights, with the labels scrambled. With networkx:

1. The middle light is the graph's centre, the node with the smallest eccentricity.
2. To unfold the grid, take a corner (a light with two wires) as `(0, 0)` and a neighbouring corner as `(side - 1, 0)`. Path lengths along the wires are Manhattan distances, so a light's distances to those two corners give its `x` and `y`.
3. The unfolded grid is right up to one of the 8 flips and rotations. Try each one, and keep the one that puts the anchor lights given in the puzzle where they belong.
