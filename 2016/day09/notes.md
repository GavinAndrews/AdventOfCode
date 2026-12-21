---
algorithms: recursion, parsing
puzzle: A file is compressed with markers: (AxB) means the next A characters appear B times. Part 1 treats what a marker repeats as plain text and wants the decompressed length; part 2 also expands markers inside the repeated text, so the file grows to billions of characters.
---

Written in Kotlin. A marker `(AxB)` repeats the next A characters B times, and `expand` only counts lengths; it never builds the text.

- **Part 1 (version 1):** a marker counts A × B, and anything inside its text is plain data: 138,735.
- **Part 2 (version 2):** the marker's text is expanded recursively first, so it counts (expanded length of the A characters) × B: 11,125,026,826. Building that text would need 11 GB; counting is instant.

In the input, markers nest up to 6 deep and never reach past the end of the marker that holds them. That is what makes the recursion on a substring work. One top-level marker makes almost all of the expanded file.

`Day9Test.kt` checks the puzzle's 8 example lines (in `test.txt`) under both versions, and both answers. The two input tests have swapped names: `solveDay9Part2` checks version 1. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the counting in Python, and checks every example and both answers.
