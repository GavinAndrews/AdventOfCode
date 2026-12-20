---
algorithms: parsing, grammar
---

Each line is a policy and a password, `lo-hi letter: password`. The solution parses it with a `ply` lexer and a small yacc grammar: a range, a candidate letter, a colon, then the password. An exclusive lexer state reads the text after the colon as a single token. That is a full parser generator for a one-line format, used here to try `ply` out. `example.py` alongside it is PLY's own calculator sample.

- **Part 1:** the letter must appear between `lo` and `hi` times.
- **Part 2:** exactly one of positions `lo` and `hi` (counting from 1) holds the letter, `at_first ^ at_second`.
