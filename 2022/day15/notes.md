---
algorithms: manhattan-geometry, intervals, line-intersection
puzzle: Sensors each report their nearest beacon. Part 1 counts the positions on one row where a beacon cannot be; part 2 finds the one position in a large square that no sensor covers.
---

Each sensor rules out a diamond: every point within its Manhattan distance of its beacon.

Part 1 cuts each diamond with the row into an interval, merges the intervals, and counts the points covered, less any beacons on the row.

Part 2 wants the one uncovered point in the square. The original solution unions the diamonds as shapely polygons and takes the hole. Without shapely: the gap must sit just outside two diamonds' edges, so intersect the diagonal lines one step beyond each diamond and test those few candidates.
