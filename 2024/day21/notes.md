---
algorithms: memoisation, dynamic-programming, bfs
---

Each robot's presses are typed by the robot one level up. To press key `b` after key `a`, that robot taps out the moves from `a` to `b` and then `A`. Going straight is never worse than zig-zagging, so only two orders matter: verticals first or horizontals first, skipping any order that crosses the gap.

`cost(a, b, level)` is memoised: the cheaper of the two orders, each costed at the level below. Part 2's 25 robots are as quick as part 1's 2.
