---
algorithms: topological-sort, networkx, priority-queue, simulation, event-ordering
---

The instructions are a directed graph of steps, an edge running from each step to the steps that must wait for it.

- **Part 1:** the order of steps when the alphabetically first ready step is always done next. That is a lexicographic topological sort, which `networkx` provides as `lexicographical_topological_sort`.
- **Part 2:** five workers, and step X takes 60 seconds plus its place in the alphabet. Each step's remaining prerequisites are counted. Whenever a worker is free it takes the first ready step, and a heap of (finish time, step) jumps the clock to the next finish. A step becomes ready when its count reaches zero.

The solution used to run at module level. It now has `read_steps`, `part1` and `part2(steps, workers, base)` functions; `part2` also returns each step's start and finish for the page. The main checks the puzzle's example (`test.txt`: CABDFE, and 15 seconds with 2 workers and no base time).
