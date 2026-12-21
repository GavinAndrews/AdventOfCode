---
algorithms: modular-arithmetic
puzzle: A deck of space cards is shuffled by dealing into a new stack, cutting and dealing with an increment. Part 1 finds where card 2019 ends up in a 10,007-card deck; part 2 wants the card at position 2020 after a huge deck is shuffled an enormous number of times.
---

Each technique moves the card at position p by a linear map, mod the deck size n:

- **Deal into new stack:** p → n − 1 − p.
- **Cut k:** p → p − k.
- **Deal with increment k:** p → k·p.

Composing two such maps gives another of the same form, so the whole shuffle folds into one pair (a, b).

- **Part 1:** apply (a, b) to card 2019 in a deck of 10,007.
- **Part 2:** a deck of 119,315,717,514,047 cards, shuffled 101,741,582,076,661 times. The repeated shuffle is the map composed with itself, done by repeated squaring (47 squarings). Then it is run backwards to find which card ends at 2020: p = (2020 − B)·A⁻¹. n is prime, so the inverse is `pow(A, -1, n)`.

`test.txt` to `test4.txt` are the puzzle's four ten-card examples, which the solution checks deck by deck. The visualisation shows each one row by row as the techniques are applied. For the real input it plots where every card sits as the map builds up, and shows part 2's squaring bits.
