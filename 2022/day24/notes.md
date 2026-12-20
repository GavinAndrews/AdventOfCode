---
algorithms: bfs, networkx, modular-arithmetic, state-space-search
---

A blizzard's position at minute `t` is its start plus `t` steps, mod the valley's width or height, so whether a square is clear at minute `t` is a lookup.

The original builds a networkx graph over `(minute, square)` for 1000 minutes and takes shortest paths. The lighter way keeps the set of squares the expedition could be on after `t` minutes, and expands it minute by minute.

Part 2 makes the trip there, back, and there again.
