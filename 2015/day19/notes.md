---
algorithms: grammar, parsing, input-structure, bfs
puzzle: A machine transforms a molecule by replacement rules, each swapping one element for several. Part 1 counts the different molecules one replacement can make; part 2 asks for the fewest replacements that build the medicine molecule from a single electron.
---

Written in Python.

- **Part 1:** try every rule at every place it matches the medicine, and count the different results: 535.
- **Part 2:** the fewest steps from `e` to the medicine: 212. A search is hopeless at this size, but the rules have a shape that fixes the answer whatever order they're used in.
  1. Read the molecule as tokens: a capital letter and any lower-case letter after it.
  2. Every rule turns one token into two, or into X Rn Y Ar, X Rn Y Y Ar or X Rn Y Y Y Ar. Rn, Y and Ar never appear on the left of a rule: they behave like brackets and commas.
  3. So each step adds one token, plus 2 for an Rn … Ar pair and 2 for each Y. The steps are tokens − Rn − Ar − 2 × Y − 1 = 295 − 34 − 34 − 14 − 1 = 212.
  4. The asserts check that shape before using the formula.

The puzzle's small examples don't have that shape, because there `e` becomes a single element. They are now in `test.txt` and `test2.txt`, and `day19.py` checks them with a plain breadth-first search (3 and 6 steps).
