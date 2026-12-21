---
algorithms: simulation, parsing
puzzle: Each instruction changes a register only if a condition on another register holds, as in b inc 5 if a > 1. Part 1 wants the largest register at the end; part 2 the highest value any register held along the way.
---

Each line is `reg inc|dec amount if other cmp value`. The registers live in a `defaultdict(int)`, so every one starts at 0, and the six comparisons map onto Python's `operator` functions.

- **Part 1:** run the program once; the largest register at the end holds 6,611.
- **Part 2:** keep the highest value any register reaches along the way: 6,619, reached about halfway through the 1,000 instructions.

The solution used to run at module level. It now has `read_program` and `run` functions (with a trace hook for the page), and the main checks the puzzle's example (`test.txt`: 1 and 10) first.
