---
algorithms: simulation, grid
puzzle: A 50 × 6 screen starts dark, and instructions light rectangles and rotate rows and columns. Part 1 counts the lit pixels; part 2 reads the letters the screen ends up showing.
---

Written in Kotlin: a 50 × 6 grid of booleans. `rect AxB` lights the top-left corner, and the rotations shift a row right or a column down one pixel at a time, as many times as asked, wrapping round.

- **Part 1:** 123 pixels are lit at the end.
- **Part 2:** the screen spells `AFBUPZBJPS`. The Kotlin prints the screen after every instruction, and the letters are read by eye.

`Day8Test.kt` runs the input and also `bonus.txt`, a second screen program kept with the day; it draws "AoC 2017". The tests check no values. The puzzle's example (a 7 × 3 screen) is now in `test.txt`. The Kotlin's screen size is fixed at 50 × 6, so it can't run the example. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the screen in Python, at either size, and checks the example's final screen and part 1.
