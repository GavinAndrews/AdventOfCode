---
algorithms: dijkstra, bfs, dynamic-programming, input-structure
puzzle: A schematic of room types, each placed either as a template of smaller rooms or as a plain room of walls, describes an endlessly recursive workshop. The puzzle wants the fewest steps across it from the leftmost column to the rightmost; part 2 is the closing star, delivering the supplies gathered over the trip.
---

The workshop expands recursively: each room is a grid of rooms, eight levels deep, far too large to build. Describe any block, at any level, by a 4x4 table of the shortest distances between the doorways in the middle of its four sides.

1. For a plain room, a BFS from each doorway gives the table.
2. For a room one level up, lay its children's tables out on its diagram, joining facing doorways with one step. A Dijkstra over those `4n^2` doorway nodes gives the new table.

This is exact only if the off-centre doorways are dead ends. The code checks that at every level, and it holds for both the example and the input, so the puzzle clearly intends it. The answer is the left-to-right entry of the top room's table.
