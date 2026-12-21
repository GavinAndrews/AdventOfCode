---
algorithms: simulation, grid, linked-list
puzzle: Instructions (U, D, L, R) move a finger over a keypad from 5, one line per button of the bathroom code; moves off the keypad are ignored. Part 1 uses an ordinary 3 × 3 keypad, part 2 a diamond-shaped one with keys 1 to D.
---

Written in Kotlin. Each key is an object that knows its up, down, left and right neighbours, or null where the keypad ends, so a move off the edge just keeps the current key. Both keypads are wired up by hand.

- **Part 1:** the 3 × 3 keypad gives `18843`.
- **Part 2:** the diamond keypad (1 at the top, D at the bottom) gives `67BB9`.

`Day2Test.kt` checks the puzzle's example in `test.txt` (`1985` and `5DB3`) and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the walk in Python, with each keypad drawn as text, and checks the example and both answers.
