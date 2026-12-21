---
algorithms: dijkstra, state-space-search, priority-queue, simulation
puzzle: A wizard's duel: each turn you cast one of five spells, some of them effects that last several turns, while paying mana. Part 1 asks for the least mana that still wins; part 2 is a hard mode that costs you a hit point every turn.
---

Written in Python: Dijkstra's search over fight states, ordered by mana spent.

1. A state is (your hit points, your mana, the boss's hit points, turns left on Shield, Poison and Recharge). Mana spent only goes up, so the first winning state popped from the queue is the cheapest win.
2. Each step plays a whole round: your effects tick, you cast a spell you can afford whose effect isn't running, then the boss's effects tick and it attacks, with 7 armour while Shield runs.
3. A win goes back into the queue rather than being returned at once: a cheaper win might still be waiting there.

- **Part 1:** 1,269 mana: poison, drain, recharge, poison, shield, recharge, poison, missile, missile.
- **Part 2:** in hard mode you lose 1 hit point at the start of each of your turns: 1,309 mana.

The search now takes the fight's numbers as arguments and keeps the spells cast, so it can check the puzzle's two example fights (10 hit points and 250 mana against a boss of 13 or 14: 226 and 641 mana, with exactly the puzzle's spells). The page's build replays the winning fights turn by turn.
