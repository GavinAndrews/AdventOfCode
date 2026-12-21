---
algorithms: number-theory, inclusion-exclusion, closed-form
puzzle: Ranges of product IDs hide invalid ones, made of a block of digits repeated. Part 1 counts blocks repeated exactly twice; part 2 any number of times; both sum the invalid IDs.
---

The invalid IDs are generated rather than searched for. A `k`-digit block `h` written twice is `h * (10^k + 1)`, so for each length the invalid IDs are evenly spaced multiples. The ones inside a range come from a ceiling and a floor division, and their sum is an arithmetic series.

Part 2 allows a block repeated any number of times. An ID like `111111` is a block repeated 2, 3 and 6 times, so the counts by repeat count overlap. Inclusion-exclusion over the repeat counts counts each ID once.
