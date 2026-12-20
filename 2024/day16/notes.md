---
algorithms: dijkstra, networkx, state-space-search
---

A state is `(cell, facing)`. A step forward costs 1 and a quarter turn costs 1000, and networkx's Dijkstra gives the best score.

For part 2, a tile is on some best path when its distance from the start plus its distance to the end, run backwards, equals the best score. That takes two Dijkstra runs.
