---
algorithms: sorting, parsing
puzzle: Each set of three numbers might be the sides of a triangle, which needs the longest side shorter than the other two together. Part 1 reads each row as a triangle; part 2 reads down the columns instead, three rows at a time.
---

Written in Kotlin. Three sides make a triangle when the longest is shorter than the other two together, so the solution sorts each triple and checks one inequality.

- **Part 1:** reading each row as a triangle, 983 are possible.
- **Part 2:** reading down the columns, three rows at a time, 1,836 are possible. The solution builds the numbers as one sequence, and a second sequence regroups it nine at a time into the column triangles.

The page places each triangle by its shape. With sides a ≤ b ≤ c it plots (a/c, b/c), so every triangle lands above the diagonal, and the possible ones are exactly those beyond the line a/c + b/c = 1.

`Day3Test.kt` checks both answers. The puzzle's examples are now in `test.txt` (5, 10, 25: impossible) and `test2.txt` (the column example: all 6 possible). There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the check in Python, and checks both examples and both answers.
