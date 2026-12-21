---
algorithms: networkx, flood-fill, 3d
puzzle: A lava droplet is scanned as unit cubes. Part 1 counts the exposed faces; part 2 only those on the outside, not facing trapped air.
---

Make a networkx 3D grid graph one cube larger than the droplet on each side.

- Part 1, the surface area, is the number of edges between lava and everything else (`edge_boundary`).
- Part 2 removes the lava, takes the connected component of a corner (the steam that can reach the outside), and counts the edges between lava and steam.
