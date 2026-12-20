---
algorithms: memoisation, dynamic-programming
---

`ways(design)` is the sum, over the towels the design begins with, of `ways(the rest)`, with an empty design counting 1. Cached, it is quick, because the same endings keep recurring. Part 1 counts the designs with at least one way; part 2 adds the ways.
