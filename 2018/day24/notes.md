---
algorithms: simulation, sorting, parsing, brute-force
puzzle: An immune system and an infection fight as armies of groups with weaknesses, immunities and initiative. Part 1 counts the winner's units; part 2 finds the smallest boost to the immune system's damage that lets it win, and counts its units.
---

Two armies of groups fight in rounds. One regular expression reads each group's line, with its optional weaknesses and immunities.

- **Target selection:** in order of effective power (units × damage), ties broken by initiative, each group picks the enemy group it would hurt most. Weakness doubles the damage and immunity cancels it. The next tie-breaks are the target's power, then its initiative.
- **Attacks:** in initiative order. A group kills whole units only: damage divided by the defender's hit points, rounded down.
- **Part 1:** fight to the end and count the winner's units. Here the infection wins, after 534 rounds.
- **Part 2:** boost the immune system's damage by 0, 1, 2, … until it wins, and count its units. Some boosts end in a stalemate: no group can kill a whole unit any more, so the battle would never finish. `fight` reports a round that kills nothing as a stalemate, which is not a win. The smallest winning boost is 119.

The main checks the puzzle's example (`test.txt`: the infection wins with 5,216 units; a boost of 1,570 lets the immune system win with 51). `fight` can record every group's units after each round, which the page's build uses.
