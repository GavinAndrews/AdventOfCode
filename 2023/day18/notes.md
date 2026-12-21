---
algorithms: shoelace-pick
puzzle: A dig plan gives the trench's edge as directions and lengths. Part 1 wants the lagoon's area; part 2 reads much larger instructions from the hex colour codes.
---

Walk the dig plan to get the polygon's corners. The shoelace formula gives the area, and Pick's theorem adds the boundary: area + border / 2 + 1 cells.

Part 2 reads huge lengths out of the hex colours. The formula doesn't care, while a flood fill would be hopeless.
