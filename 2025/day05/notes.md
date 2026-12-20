---
algorithms: intervals, binary-search, sorting
---

Sort the fresh ranges and merge the overlapping or touching ones in one sweep. Part 1 checks each ID with `bisect` against the merged starts. Part 2 is just the total length of the merged ranges.
