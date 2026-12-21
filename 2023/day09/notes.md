---
algorithms: polynomial, recursion
puzzle: Each line is a sequence of readings, extrapolated by taking differences until they are all zero. Part 1 sums the next values; part 2 the values before the first.
---

Take differences repeatedly until a row is all zeros. Working back up, each row's next value is its last value plus the next value of the row below, so `next_value` is a short recursion: the last reading plus the next value of the differences.

Part 2 wants the value before the first, which is the next value of the history reversed.

The main checks the puzzle's example (`test.txt`: 114 and 2). The page also shows the same answer as a binomial-weighted sum of the readings: the next value of a polynomial sampled at equal steps.
