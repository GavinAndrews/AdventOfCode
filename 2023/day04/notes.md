---
algorithms: sets, dynamic-programming
puzzle: Scratchcards list winning numbers and the numbers you have. Part 1 scores points that double with each match; part 2 lets each card win copies of the cards after it, and counts all the cards.
---

A card's matches are the size of the intersection of its two sets of numbers. Part 1 scores `2^(matches-1)`.

In part 2, winning cards win copies of the cards after them. Go through the cards in order, adding each card's copy count to the next `matches` cards. A single pass does it.
