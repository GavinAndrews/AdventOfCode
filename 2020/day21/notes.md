---
algorithms: sets, constraint-propagation, parsing
---

Each allergen is in exactly one ingredient, so that ingredient must appear in every food that lists the allergen. Intersecting those foods' ingredient sets gives each allergen's candidates. Any ingredient outside every candidate set is safe, and part 1 counts their appearances.

Part 2 eliminates like a sudoku: an allergen down to one candidate fixes that ingredient, which is removed from every other allergen's set, round after round until each has one. The canonical list is the ingredients sorted by allergen.
