---
algorithms: simulation, intervals
---

Part 1 expands the disk into blocks and compacts it with two pointers: the first gap from the left and the last file block from the right.

Part 2 moves whole files, highest ID first, into the leftmost gap that fits. Files and gaps are kept as `(start, length)` spans. The space a file leaves behind can be ignored, because every file still to move starts to its left.
