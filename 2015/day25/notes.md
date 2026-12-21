---
algorithms: modular-arithmetic, closed-form
puzzle: A weather machine's codes fill an infinite grid diagonal by diagonal, each code derived from the last by multiplying and taking a remainder. The puzzle asks for the code at a given row and column.
---

Written in Python. Rather than fill the grid code by code, it works out where the target sits and jumps straight there.

1. The grid fills along diagonals, and diagonal d holds d codes. So (row, column) is on diagonal d = row + column − 1, and is code number (d − 1)d / 2 + column. For row 2,978, column 3,083 that is code 18,361,853.
2. Each code is the last times 252533 mod 33554393, so code n is 20151125 × 252533^(n − 1) mod 33554393. Python's three-argument `pow` computes that by repeated squaring, in 25 steps rather than 18 million multiplications.

**Answer:** 2,650,453. The puzzle's corner of the grid (6 × 6 codes) is now in `test.txt`, and `day25.py` checks all 36 of them and the two fill-order examples.
