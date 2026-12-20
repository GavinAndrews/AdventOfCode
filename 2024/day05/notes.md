---
algorithms: sorting, topological-sort
---

The rules give an order for every pair of pages that share an update, so they work as a comparison function. Sort each update with `functools.cmp_to_key`.

An update is already in order if sorting leaves it unchanged. Part 1 adds the middle pages of those, and part 2 the middle pages of the others once sorted.
