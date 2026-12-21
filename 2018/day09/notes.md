---
algorithms: deque, simulation, linked-list
puzzle: Elves take turns placing numbered marbles in a circle, and each multiple of 23 instead scores itself and the marble seven places back. Part 1 wants the winning score; part 2 plays on to a last marble 100 times larger.
---

The marble circle is a deque with the current marble at its right end, so moving round the circle is a rotation and inserting or removing is an append or a pop at the end.

- A normal marble goes between the marbles one and two clockwise of the current one: rotate left by 1, then append.
- A multiple of 23 is kept. The player also takes the marble seven counter-clockwise (rotate right by 7, pop), and the marble clockwise of it becomes current (rotate left by 1).

- **Part 1:** the winning score.
- **Part 2:** the same with the last marble 100 times larger: 7.2 million moves, each one O(1) in the deque. It runs in about a second.

The solution used to run at module level. It now has `read_game` and `high_score(players, last)` functions, and the main checks the puzzle's six games (`test.txt`–`test6.txt`) first.
