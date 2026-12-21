---
algorithms: cellular-automaton, bit-manipulation, cycle-detection, sets, recursion
puzzle: Bugs on a 5 × 5 grid live or die each minute by how many neighbours have bugs. Part 1 wants the biodiversity rating of the first layout to appear twice; part 2 makes the grid recursive, each middle tile a whole grid, and counts the bugs after 200 minutes.
---

The bug rule: a bug dies unless exactly one neighbour has a bug, and an empty tile becomes infested when one or two neighbours do.

- **Part 1:** the 25 tiles fit in one integer, tile *i* as bit *i*, so the integer is already the biodiversity rating. Step and keep every layout in a set until one comes round again.
- **Part 2:** the middle tile of each grid is a whole grid one level down. The bugs are a set of (level, row, column). A tile's neighbours come from up to three places:
  - **Off the edge:** the tile next to the middle, one level out.
  - **Onto the middle:** the 5 tiles along the facing edge, one level in.
  - **Otherwise:** the plain neighbour on the same level.

  Each minute every bug adds one to each of its neighbours' counts, and only tiles with a count can change. After 200 minutes, count the bugs.

`test.txt` holds the puzzle's example, which the solution checks (2129920, and 99 bugs after 10 minutes). The visualisation runs both parts in the page.
