---
algorithms: memoisation, dynamic-programming, recursive-descent
---

`arrangements(springs, groups)` looks at the first spring:

- `.` skips it.
- `#` must start the next group: the next `n` springs must not include a `.`, and the one after must not be `#`.
- `?` tries both.

With `lru_cache`, part 2's five-fold unfolded records are quick.
