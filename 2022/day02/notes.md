---
algorithms: modular-arithmetic, hash-map
puzzle: A strategy guide for rock, paper, scissors gives the elf's move and a second letter. Part 1 reads the letter as your move, part 2 as the result you need; both want your total score.
---

Each round scores the shape played plus 0, 3 or 6 for the outcome. Rock, paper and scissors form a cycle, so who wins is a difference mod 3.

Part 2 reads the second column as the outcome needed instead, and works backwards to the shape to play.
