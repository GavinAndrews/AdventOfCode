---
algorithms: parsing, simulation
puzzle: A stream of groups in nested braces, with garbage between < and > in which ! cancels the next character. Part 1 scores each group by its depth and adds them up; part 2 counts the characters of garbage.
---

One pass over the stream, character by character, with a depth counter and two flags: inside garbage (between `<` and `>`), and skip the next character (after `!`, which only appears inside garbage).

- **Part 1:** outside garbage, `{` opens a group one deeper than the one around it, and scores its depth; `}` closes it. The input's 1,077 groups, at most 22 deep, score 10,050.
- **Part 2:** count the characters inside garbage, leaving out the `<` `>` and anything cancelled: 4,482. Garbage makes up most of the 13,689-character stream, and 2,715 `!` cancel a character.

The solution used to run at module level. It now has `read_stream` and `process` functions (with a trace hook for the page). The main checks all 15 of the puzzle's examples: `test.txt`–`test8.txt` for the score, `test9.txt`–`test15.txt` for the garbage count.
