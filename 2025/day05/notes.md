---
algorithms: intervals, binary-search, sorting
puzzle: A list of fresh ingredient ID ranges, some overlapping, and a list of IDs. Part 1 counts the fresh IDs on the list; part 2 counts every ID the ranges cover.
---

Sort the fresh ranges and merge the overlapping or touching ones in one sweep. Part 1 checks each ID with `bisect` against the merged starts. Part 2 is just the total length of the merged ranges.
