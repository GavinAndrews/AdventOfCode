---
algorithms: bfs, travelling-salesman, permutations, grid
puzzle: A robot in the air ducts starts at location 0 and must visit every other numbered location on the map. Part 1 wants the fewest steps to do it; part 2 also returns to 0 at the end.
---

Written in Kotlin. A breadth-first search from each numbered location over the open squares of the map gives the distance from it to every other location. With only eight locations, every order of visiting 1–7 from 0 can be tried.

- **Part 1:** the shortest of the 5,040 orders, 0 → 4 → 2 → 1 → ... , takes 462 steps.
- **Part 2:** the same, but ending back at 0: 676 steps (0 → 1 → 7 → 6 → 3 → 5 → 4 → 2 → 0).

`Day24Test.kt` checks both answers (it reads the input by its old `main/aoc2016/...` path). The puzzle's example (14 steps) is now in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python, keeping the BFS parents so the actual paths can be drawn, and checks the example and both answers.
