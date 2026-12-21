---
algorithms: brute-force, grid
puzzle: Patterns of ash and rocks each have a line of reflection. Part 1 summarises the lines; part 2 fixes exactly one smudge per pattern, which gives a new line.
---

For each possible mirror line, count the cells that differ between each row and its reflection, as far as both sides go. Part 1 wants the line with no differences, and part 2 (the smudge) the line with exactly one. Columns are handled as rows of the transposed pattern.

The `day13.py` here prints a total that matches neither recorded answer. The visualisation's build re-solves the day.
