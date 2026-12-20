---
algorithms: bfs, recursion, networkx
---

A maze shaped like a donut. Two open tiles with the same two-letter label (written in the margins) are joined by a portal. The labels are found by looking for letters next to open tiles, reading them top to bottom or left to right.

- **Part 1:** every open tile is a `networkx` node, joined to its open neighbours, and each portal pair is joined by an edge. `nx.shortest_path` from AA to ZZ gives the answer.
- **Part 2:** the maze is recursive. An inner portal leads one level down into a copy of the maze, and an outer one leads back up. On level 0 the outer portals are walls, and AA and ZZ exist only there. The solution copies the maze into 30 levels and links each inner portal to the outer one a level below, then searches again. A tile counts as outer when its letters lie towards the nearer edge, worked out from the maze's middle. 30 levels is enough here: the path goes 25 deep.

`part1()` and `part2()` each read the maze into module globals, so they must not both run in one process: the portal lists would be doubled. The visualisation's build runs each part on its own and reads the path from what it prints. All three puzzle examples are in `test.txt` to `test3.txt`. In part 2 the second one has no way out, as the puzzle says.
