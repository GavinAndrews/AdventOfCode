---
algorithms: simulation, input-structure, closed-form
puzzle: A flawed frequency transmission builds each digit of a signal from all the digits, through a repeating pattern. Part 1 runs 100 phases on the signal; part 2 repeats the signal 10,000 times and reads a message at an offset given by its first seven digits.
---

Each FFT phase makes output digit *i* from every input digit. Each digit is multiplied by the pattern 0, 1, 0, −1, with every value repeated *i* + 1 times and the first one skipped; the products are summed and only the last digit is kept.

- **Part 1:** run 100 phases exactly as described, with a generator yielding the repeated pattern. That is 650² multiplications a phase, slow in Python (about 10 s) but fine.
- **Part 2:** the signal is repeated 10,000 times (6.5 million digits), and the message sits at the offset given by its first seven digits. The offset is past the middle (92% of the way in here). There, the pattern for digit *i* is 0 up to *i* and then 1 to the end, so each new digit is the sum of the digits from it to the end, mod 10. Keep only the tail from the offset (520,987 digits) and, each phase, sum it once from the end backwards. The solution asserts that the offset really is in the second half.

`test.txt` to `test3.txt` are the puzzle's part 1 examples and `test4.txt` to `test6.txt` its part 2 examples; the solution checks all six. The visualisation runs the FFT in the page, using prefix sums so that each digit is a few range sums.
