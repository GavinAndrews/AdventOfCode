---
algorithms: brute-force, parsing
---

Written in Python. Incrementing a password counts in base 26, a to z, carrying from the right.

1. A valid password has a straight of three letters, two different pairs, and none of i, o and l.
2. Count upwards until one is valid.
3. A speed-up: once a password has i, o or l, every password until that letter changes is invalid too. So bump that letter and set everything after it to a.

- **Part 1:** after cqjxjnds comes cqjxxyzz, 172,429 candidates later.
- **Part 2:** after that comes cqkaabcc, another 664,911 candidates on.

`day11.py` now checks the puzzle's examples: the three passwords that break a rule, and the next passwords after abcdefgh and ghijklmn.
