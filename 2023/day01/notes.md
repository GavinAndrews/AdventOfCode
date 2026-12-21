---
algorithms: parsing, regex
puzzle: Each line of a calibration document hides a value made from its first and last digits. Part 1 uses only numerals; part 2 also counts the spelled-out words one to nine; both sum the values.
---

Find the first digit from the left and the last from the right, and read them as a two-digit number.

In part 2 the words `one` to `nine` count as digits too. Scanning from each end separately keeps overlapping words right: `eightwo` starts with eight and ends with two. Replacing the words in place would get that wrong.
