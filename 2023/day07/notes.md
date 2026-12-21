---
algorithms: sorting
puzzle: Camel Cards: hands of five cards are ranked by type and then card by card, and each wins its bid times its rank. Part 2 makes J a joker that stands in for any card.
---

A hand's type comes from its card counts sorted largest first: `[5]`, `[4,1]`, `[3,2]` and so on. Comparing those lists orders the types, and ties are broken card by card, so each hand gets a sort key.

In part 2, `J` is a joker. It joins whichever other card is most common, and it is the weakest card when breaking ties.
