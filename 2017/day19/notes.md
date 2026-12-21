---
algorithms: grid, simulation
puzzle: A packet follows a diagram of tubes from the top, turning only at +, and passes letters on the way. Part 1 wants the letters in order; part 2 the number of steps.
---

The packet enters at the `|` in the top row heading down. It goes straight on through crossings and letters, and at a `+` turns left or right, whichever way the path continues (the cell there isn't a space). The walk stops when the cell ahead is a space or off the map.

- **Part 1:** the letters collected in order: ITSZCJNMUO.
- **Part 2:** the number of cells visited, counting the first: 17,420.

Directions are (dr, dc); the two turns at a `+` are (dc, dr) and (−dc, −dr). The solution used to run at module level. It now has `read_grid` and `follow` functions (with a trace hook for the page), and the main checks the puzzle's example (`test.txt`: ABCDEF, 38) first.
