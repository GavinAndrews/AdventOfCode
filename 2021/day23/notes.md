---
algorithms: dijkstra, state-space-search, priority-queue
puzzle: Amphipods of four kinds must sort themselves into their rooms by way of a hallway, each kind costing more energy per step. Part 1 wants the least energy with rooms two deep; part 2 with rooms four deep.
---

A state is the whole burrow: the hallway and the rooms. An amphipod's only useful moves are from its room to a hallway spot, or from the hallway (or another room) into its own room once that room holds only its own kind.

Dijkstra over those states, with a heap, gives the least energy. Part 2 unfolds the rooms to four deep.
