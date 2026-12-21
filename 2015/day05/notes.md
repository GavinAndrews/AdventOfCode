---
algorithms: regex, parsing
puzzle: A list of strings must be sorted into naughty and nice. Part 1's nice strings have three vowels, a doubled letter, and none of ab, cd, pq or xy; part 2 swaps in new rules: a letter pair that appears twice without overlapping, and a letter repeated with exactly one letter between.
---

Written in Kotlin. Each rule is a count, a substring test or a regular expression with a back-reference.

- **Part 1:** at least three vowels, a double letter (`(.)\1`), and none of ab, cd, pq and xy: 238 nice strings.
- **Part 2:** a pair that appears twice without overlapping (`(..).*\1`) and a letter repeated with one between (`(.).\1`): 69 nice strings.

`Day5Test.kt` checks the puzzle's examples for both sets of rules and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the rules in Python with the same regular expressions, and checks the same values.
