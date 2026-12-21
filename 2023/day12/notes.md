---
algorithms: memoisation, dynamic-programming, recursive-descent
puzzle: Rows of springs, some unknown, with the sizes of the runs of damaged ones. Part 1 counts the possible arrangements per row; part 2 unfolds each row to five copies first.
---

`arrangements(springs, groups)` looks at the first spring:

- `.` skips it.
- `#` must start the next group: the next `n` springs must not include a `.`, and the one after must not be `#`.
- `?` tries both.

With `lru_cache`, part 2's five-fold unfolded records are quick.
