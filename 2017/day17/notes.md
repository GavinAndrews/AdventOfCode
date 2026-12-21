---
algorithms: simulation, linked-list, closed-form
puzzle: A spinlock builds a circular buffer, stepping forward a fixed number of places before each insertion. Part 1 wants the value after 2017 once 2017 is in; part 2 the value after 0 once 50 million values are in.
---

The spinlock steps forward a fixed number of places round a circular buffer, inserts the next value after where it stopped, and continues from the new value.

- **Part 1:** 2017 insertions are few enough to build the buffer as a Python list with `insert`. The answer is the value after 2017: 1,547.
- **Part 2:** the value after 0 once 50 million values are in. Everything is inserted *after* something, so 0 never moves from index 0, and only insertions at index 1 matter. The solution tracks just the position and the buffer size, remembering the last value inserted at index 1. It speeds up further by jumping over runs of insertions that can't wrap round: each one adds step + 1 to the position. That takes 0.1 seconds, and only 23 values ever land right after 0, the last 31,154,878.

The solution used to run at module level. It now has `read_step`, `spin`, `part1` and `part2` functions (with a trace hook for the page). The main checks the puzzle's example (`test.txt`, step 3: 638, and its picture after 9 insertions) first.
