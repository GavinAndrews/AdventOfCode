---
algorithms: parsing
puzzle: A file holds string literals with escape sequences. Part 1 compares the characters of code with the characters they stand for in memory; part 2 escapes each literal again and asks how much longer the result is.
---

Written in Python. Each line is a double-quoted string literal using `\\`, `\"` and `\x` with two hex digits.

1. Those are Python's own escapes, so `ast.literal_eval` decodes each literal exactly. A `\xHH` becomes one character, which is all that matters for a count.
2. Re-encoding wraps the string in two new quotes and puts a backslash before every `"` and `\`, so it grows by 2 plus their count. No encoding is actually done.

- **Part 1:** characters of code minus characters in memory: 1,350.
- **Part 2:** re-encoding adds 2,085 characters.

The puzzle's four example strings (12 and 19) are now in `test.txt`, and `day08.py` checks them.
