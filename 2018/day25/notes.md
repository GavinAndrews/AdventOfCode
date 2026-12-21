---
algorithms: bfs, connected-components, union-find, networkx
puzzle: Points in four dimensions join into constellations when within Manhattan distance 3 of one another, directly or through a chain. The single part counts the constellations.
---

The fixed points have four coordinates. Two points are linked when their Manhattan distance is 3 or less, and a constellation is a connected group of linked points.

- **Part 1:** take a point not yet placed, gather everything reachable from it through links (a breadth-first search), and call that one constellation. Repeat until every point is placed. The 1,475 points form 370: 244 points are on their own, and one constellation has 699 points.

`day25.py` is a breadth-first search, and its main checks the puzzle's four examples first (`test.txt` to `test4.txt`: 2, 4, 3 and 8). `day25b.py` gets the same answer with `networkx`'s `number_connected_components`. The page shows the points in two flat views of the four dimensions, x–y and z–t, and adds the constellations one at a time.
