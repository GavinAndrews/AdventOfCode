---
algorithms: 3d, hash-map, bfs
---

Each scanner sees its beacons in its own unknown orientation.

1. A fingerprint for each scanner is the multiset of squared distances between its beacons, which no rotation changes. Scanners that share many distances probably overlap.
2. To match two scanners, try the 24 rotations. For each, vote with a `Counter` on the offset between every pair of beacons. 12 votes for one offset place the scanner.
3. A BFS from scanner 0 places them all.

Part 2 is the largest Manhattan distance between two scanners.
