---
algorithms: parsing, recursion, trees
puzzle: The elves' books are one large JSON document. Part 1 adds up every number in it; part 2 does the same but ignores any object (and everything inside it) that has "red" as a value.
---

Written in Python with the `json` module.

1. Walk the parsed document recursively: a number counts itself, lists and objects add up what they hold (for objects, the values, since keys are strings), and strings count 0.
2. Part 2 has one flag: when it's set, an object with "red" among its values adds 0. A list holding "red" still counts.

- **Part 1:** every number adds up to 191,164.
- **Part 2:** without red objects, 87,842. 92 red objects sit outside any other (77 more are nested inside those), and between them they hold 103,322.

The puzzle's small examples for both parts are now checked by `day12.py`. The page draws the whole document as an icicle chart.
