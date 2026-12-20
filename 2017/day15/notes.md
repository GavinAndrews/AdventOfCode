---
algorithms: modular-arithmetic, bit-manipulation, brute-force
---

Each generator computes value × factor mod 2,147,483,647 (16807 for A, 48271 for B), and the judge compares the lowest 16 bits of each pair.

A Python loop of 80 million steps is slow, so the solution makes values a million at a time with numpy. With P[j] = factor^j mod M, the next chunk is (last value × P) mod M, and every product fits in int64 because each number is below 2³¹.

- **Part 1:** 650 matches in the first 40 million pairs, close to the 610 that chance (1 in 65,536) predicts.
- **Part 2:** A hands over only multiples of 4 and B only multiples of 8. Generate each stream in chunks, keep the values that pass, and compare the first 5 million: 336 matches. Their lowest 2 bits already agree, so chance gives about 1 in 16,384 here, or 305.

The solution used to run at module level. It now has `read_starts`, `part1` and `part2` functions around `stream` and `judge`. The main checks the puzzle's example (`test.txt`, starts 65 and 8921: the first five values, 1 match in 5 pairs, 588 and 309) first.
