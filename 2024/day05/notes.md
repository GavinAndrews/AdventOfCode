---
algorithms: sorting, topological-sort
puzzle: Rules say which pages must be printed before others, and updates list pages. Part 1 sums the middle pages of the updates already in order; part 2 puts the others in order and sums theirs.
---

The rules give an order for every pair of pages that share an update, so they work as a comparison function. Sort each update with `functools.cmp_to_key`.

An update is already in order if sorting leaves it unchanged. Part 1 adds the middle pages of those, and part 2 the middle pages of the others once sorted.
