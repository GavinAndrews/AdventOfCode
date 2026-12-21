---
algorithms: networkx, connected-components, flood-fill
puzzle: A garden map of plant regions needs fencing. Part 1 prices each region by area × perimeter; part 2 by area × number of sides.
---

A region is a connected component of same-letter plots. Its perimeter counts each plot side that faces another region or the edge of the map.

For part 2, a region's number of sides equals its number of corners. Each plot checks its four diagonal corners for the convex and concave patterns.
