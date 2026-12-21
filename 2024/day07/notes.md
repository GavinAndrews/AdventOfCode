---
algorithms: backtracking, recursive-descent
puzzle: Equations have a test value and numbers to be combined left to right. Part 1 allows + and ×; part 2 also allows joining digits with ||; both sum the test values that can be made.
---

Each equation asks whether some choice of operators between the numbers, evaluated left to right, makes the test value.

The visualisation's solver works backwards from the test value: the last operator must undo the last number.

- It could be `||` only if the target ends in that number's digits.
- It could be `*` only if the number divides the target.
- It could always be `+`, if the target is big enough.

That prunes almost every branch. The original solutions tried every combination of operators.
