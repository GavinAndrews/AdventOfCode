---
algorithms: simulation, cycle-detection
puzzle: Round rocks roll on a platform when it is tilted, stopping at square rocks. Part 1 tilts north and weighs the load; part 2 spins north, west, south and east a billion times first.
---

Tilting rolls every round rock as far as it goes: between square rocks, a column just sorts its round rocks to one end. A spin cycle tilts north, west, south and east, done as tilt-and-rotate four times.

A billion cycles is too many, but the platform soon repeats. Remember each state's first cycle, find the period, and skip ahead to the equivalent cycle.
