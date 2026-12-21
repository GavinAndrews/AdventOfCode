---
algorithms: dfs, backtracking, recursion
puzzle: Components with two ports join into bridges starting from a 0 port, each port matching the next. Part 1 wants the strongest bridge; part 2 the strongest of the longest bridges.
---

A bridge starts at a 0 port. Each next component must have a port matching the free end, and its other port becomes the new free end. Each component can be used once.

A recursive generator builds every possible bridge depth-first, yielding (length, strength, path) for each, and the parts are two `max` calls over the list:

- **Part 1:** the highest strength, here 2,006 from a bridge of 33 components.
- **Part 2:** the highest (length, strength), strength 1,994 from one of the bridges of 34 components.

The input's 57 components make 568,546 bridges, built in about 4 seconds. The path is a linked pair (last component, rest of the path), so extending it costs nothing; `unwind` turns it into a list for the page. Carrying a tuple instead made the search 2.5 times slower.

The solution used to run at module level. It now has `read_parts`, `bridges`, `unwind` and `solve` functions, and the main checks the puzzle's example (`test.txt`: 31 and 19) first.
