---
algorithms: parsing, brute-force
puzzle: One of 500 Aunt Sues sent a gift, and an analyser reads ten compounds from its wrapping; for each Sue you remember only three facts. Part 1 finds the Sue whose facts all match; in part 2 some readings are really lower or upper bounds.
---

Written in Python. Each of the 500 Sues lists only 3 of the 10 compounds; the other 7 are unknown, so they can't rule her out.

- **Part 1:** a Sue matches if every compound she lists equals the ticker tape's reading. Only Sue 213 does.
- **Part 2:** cats and trees are really "more than" readings, and pomeranians and goldfish "fewer than". Only Sue 323 matches then.

Both parts assert that exactly one Sue is left. The puzzle has no example, so `day16.py` checks the matching rule on a few made-up Sues instead. The page crosses the Sues off one reading at a time.
