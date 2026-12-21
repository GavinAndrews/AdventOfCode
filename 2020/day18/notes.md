---
algorithms: expression-evaluation, parsing, recursive-descent
puzzle: Homework of expressions with new precedence rules. Part 1 evaluates + and * left to right; part 2 puts + before *; both sum the results.
---

The expressions are ordinary arithmetic with unusual precedence. The solution builds a real lexer and parser with **ply** (Python lex/yacc): tokens for numbers, brackets, `+` and `*`, and a grammar of four rules. Only yacc's precedence table changes between the parts:

- **Part 1:** `('left', 'PLUS', 'TIMES')`, one level, so strictly left to right.
- **Part 2:** `TIMES` declared below `PLUS`, so addition binds tighter.

The answer is the sum of every line's value. Without a parser generator the same works by rewriting: take an innermost bracket, apply the operation the rules pick, replace it by its value, and repeat. The visualisation steps through that.
