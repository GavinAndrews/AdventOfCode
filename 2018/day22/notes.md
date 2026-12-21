---
algorithms: dynamic-programming, dijkstra, state-space-search, networkx
puzzle: A cave's regions are rocky, wet or narrow, worked out from its depth and each region's neighbours. Part 1 adds up the risk levels from the mouth to the target; part 2 wants the fastest way there, where moving takes a minute and switching between torch, climbing gear and neither takes seven.
---

Each region's geologic index is built from its neighbours, row by row: x × 16807 on the top edge, y × 48271 on the left edge, and elsewhere the product of the erosion levels to the left and above. Erosion is (index + depth) mod 20183, and erosion mod 3 is the type: rocky, wet or narrow.

- **Part 1:** add up the types (0, 1, 2) over the rectangle from the mouth to the target.
- **Part 2:** each type allows two of the three tools: torch, climbing gear, or neither. A state is (x, y, tool). Moving to a neighbour with a tool both regions allow costs 1 minute, and switching tools in place costs 7. `networkx`'s Dijkstra finds the fastest route from (0, 0, torch) to (target, torch). The map extends 100 squares past the target, because the best route can wander beyond it.

The solution runs at module level on `input.txt`. The page's build executes its functions on the puzzle's example cave (`test.txt`: depth 510, target 10,10) as well, and records the route by standing in for `networkx`'s `dijkstra_path_length`. The input's route takes 1,015 steps and 10 tool changes. The page folds that long, narrow cave into bands.
