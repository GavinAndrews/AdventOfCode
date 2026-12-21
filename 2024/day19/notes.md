---
algorithms: memoisation, dynamic-programming
puzzle: Towel patterns of coloured stripes are laid end to end to make designs. Part 1 counts the designs that can be made; part 2 sums the number of ways to make each.
---

`ways(design)` is the sum, over the towels the design begins with, of `ways(the rest)`, with an empty design counting 1. Cached, it is quick, because the same endings keep recurring. Part 1 counts the designs with at least one way; part 2 adds the ways.
