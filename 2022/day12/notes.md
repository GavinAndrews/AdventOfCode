---
algorithms: bfs, networkx
puzzle: A heightmap of letters, where each step may climb at most one level. Part 1 wants the fewest steps from S to E; part 2 from any lowest square.
---

Heights run from a to z, and a step may climb at most one. A networkx directed graph has an edge wherever a step is allowed, and the shortest path from S to E is part 1. Part 2 takes the shortest from any `a`.

Searching backwards from E gives every square's distance in one BFS.
