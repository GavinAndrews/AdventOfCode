---
algorithms: grid, 3d, simulation
---

Part 1 walks the map, wrapping round to the other side of each row or column.

Part 2 folds the map into a cube. The solution gives each face a 3D position and orientation using a small `V3` vector class, so leaving one face's edge maps to the right edge and direction on the face next to it on the cube. This works for any net, not just a hand-coded one.
