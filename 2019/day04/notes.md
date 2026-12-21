---
algorithms: brute-force
puzzle: A six-digit password in a range has digits that never decrease and two adjacent digits the same. Part 1 counts such numbers; part 2 also needs a pair that is not part of a longer run.
---

A password is a six-digit number in the range. Its digits never decrease from left to right, and two adjacent digits are the same.

- **Part 1:** check every number in the range. `check()` compares each digit with the next, then groups the digits into runs with `itertools.groupby`. It needs a run of at least 2.
- **Part 2:** some run must be exactly 2 long, a pair that isn't part of a larger group. So 111122 passes, but 123444 fails.

Hardly any numbers have digits that never decrease. Of the 461,822 numbers in this range only 896 do, and 889 of those have a pair. The page shows that funnel, where the candidates fall in the range, and how they split by their run lengths. It also has a box to check any number against the rules. On the site it uses the whole six-digit range, from 100,000 to 999,999, instead of the puzzle input.

`part()` used to print its count; it now returns it. A small `valid()` wraps `check()`'s exceptions, so the main can assert the puzzle's six example passwords first.
