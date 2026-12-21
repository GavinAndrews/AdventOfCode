---
algorithms: stack, brute-force
puzzle: A polymer is a string of units, and two neighbours of the same letter but opposite case react and vanish. Part 1 wants the length once nothing more reacts; part 2 removes every unit of one letter first and wants the shortest result.
---

Two neighbouring units react when they are the same letter in opposite cases, and both vanish, which can bring two new units together.

- **Part 1:** one pass with a stack. Each unit either cancels the unit on top of the stack (same letter, other case) or is pushed. A reaction only ever brings together the units on either side of it, and the stack compares exactly those, so one pass reaches the fully reacted polymer. Here 10,978 of 50,000 units are left.
- **Part 2:** remove every unit of one letter, react, and keep the shortest result over all 26 letters. Removing a letter and reacting can be done in either order, so each try starts from part 1's result rather than the full polymer. Removing s gives 4,840.

The solution used to run at module level. It now has `part1` and `part2` functions, and the main checks the puzzle's example (`test.txt`: 10 and 4) first.
