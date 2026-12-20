---
algorithms: sets, dynamic-programming
---

A card's matches are the size of the intersection of its two sets of numbers. Part 1 scores `2^(matches-1)`.

In part 2, winning cards win copies of the cards after them. Go through the cards in order, adding each card's copy count to the next `matches` cards. A single pass does it.
