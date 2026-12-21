---
algorithms: simulation, sliding-window
puzzle: Two elves make recipes on a scoreboard that starts with 3 and 7, adding the digits of their scores' sum each step and moving on. Part 1 wants the ten scores after the input's number of recipes; part 2 counts the recipes before the input's digits first appear.
---

The scoreboard starts with 3 and 7, and two elves stand on recipes 0 and 1. Each step adds their two scores and appends the digits of the sum to the board, one recipe or two. Then each elf moves forward 1 plus its current recipe's score, wrapping round the board.

- **Part 1:** grow the board to *n* + 10 recipes and read the ten after the first *n*.
- **Part 2:** grow the board until the input's digits appear, checking the last digits after every step. A step can add two recipes, so the check looks at the window ending at the last recipe and the one ending a recipe earlier. Here the input turns up after 20,181,148 recipes.

The solution used to run at module level. It now has `part1(n)` and `part2(pattern)` functions, and the main checks the puzzle's eight examples. `part2` now takes the pattern as a string, because read as a number the example `01245` loses its leading zero.
