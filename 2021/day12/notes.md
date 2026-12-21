---
algorithms: dfs, memoisation
puzzle: Caves joined by passages, big ones visitable any number of times and small ones once. Part 1 counts the paths from start to end; part 2 lets one small cave be visited twice.
---

Count the paths from `start` to `end` by depth-first search. Small caves may be visited once; in part 2, a single small cave may be visited twice.

The count depends only on the current cave, the small caves seen so far, and whether the spare visit has been used, so it is cached on those.
