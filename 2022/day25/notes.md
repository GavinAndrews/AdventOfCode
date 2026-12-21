---
algorithms: number-theory
puzzle: Fuel requirements are written in SNAFU, a base 5 with digits from −2 to 2. The single part sums them and writes the total in SNAFU.
---

SNAFU is base 5 with the digits -2 to 2. Converting to decimal is a positional sum. Converting back takes `n % 5`: a remainder of 3 or 4 becomes `=` or `-` and carries one into the next digit.
