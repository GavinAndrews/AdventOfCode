---
algorithms: sliding-window, sets
puzzle: A datastream of letters. Part 1 wants where the first run of four different characters ends; part 2 the first run of fourteen.
---

Slide a window along the stream and stop at the first position where the last 4 characters (14 in part 2) are all different, which is when the window's set has full size.
