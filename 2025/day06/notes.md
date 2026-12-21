---
algorithms: parsing
puzzle: A worksheet of maths problems laid out in columns, each a stack of numbers with + or * below. Part 1 reads the numbers by rows; part 2 reads cephalopod-style, digits down the columns from the right; both sum the answers.
---

The worksheet is a grid of characters, padded to an equal width. A column that is blank in every row separates two problems.

Part 1 reads each problem's rows as numbers. Part 2 reads its columns instead, right to left. Either way, the operator in the bottom row is applied with `sum` or `prod`.
