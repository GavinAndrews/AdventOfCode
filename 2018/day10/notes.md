---
algorithms: simulation, input-structure
puzzle: Points of light each move in a straight line, and at one moment they spell a message. Part 1 is the message; part 2 is how many seconds it took to appear.
---

Each point moves in a straight line: at time *t* it is at position + *t* × velocity. The message appears when the points are packed tightest. The solution measures that as the smallest height (top row to bottom row). The height falls steadily until the message and rises after it, so it steps *t* forward until the next second would be taller.

- **Part 1:** the message. The solution prints the picture and reads it with a table of letter shapes (6 wide, 10 tall), holding the letters this input uses. Here it reads AJZNXHKE.
- **Part 2:** the number of seconds, 10,905.

The solution used to run at module level. It now has `read_points`, `settle`, `picture` and `read_letters` functions. The main checks the puzzle's example (`test.txt`: it settles after 3 seconds, 8 rows tall). The example spells HI in a smaller font that the letter table doesn't cover.
