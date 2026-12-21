---
algorithms: simulation, parsing
puzzle: Santa follows a string of brackets through a tall building: ( takes him up a floor and ) down one, starting from floor 0. Part 1 asks which floor he finishes on; part 2 asks how many brackets it takes before he first steps into the basement (floor −1).
---

Written in Kotlin: one pass over the brackets, going up a floor for `(` and down for `)`, and remembering the first position where the floor is −1.

- **Part 1:** Santa ends on floor 138.
- **Part 2:** bracket 1,771 first takes him into the basement.

`Day1Test.kt` checks the puzzle's nine part 1 examples and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the walk in Python, and checks the same examples, the part 2 examples and both answers.
