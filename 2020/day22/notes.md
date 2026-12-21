---
algorithms: simulation, recursive-descent, sets, deque
puzzle: Two players play a card game, the higher card winning each round. Part 1 plays Combat and scores the winner's deck; part 2 plays Recursive Combat, where some rounds are settled by sub-games.
---

Part 1 plays Combat directly with two lists: pop each player's top card, and the higher card's owner appends both.

Part 2's Recursive Combat calls itself. If both players hold at least as many cards as the card they drew, a sub-game on copies of that many cards decides the round. Each game keeps a set of the positions it has seen, as tuples of both decks, and a repeat ends the game in player 1's favour. That set is what stops infinite games.

On the real input that is over 21,000 games and nearly 2 million rounds. A `deque` would make the pops from the front cheaper. The solution comes with unit tests (`tests.py`) for the example and the input.
