---
algorithms: lcm-of-cycles, input-structure
---

Part 1 follows the left/right instructions from `AAA` to `ZZZ`.

Part 2 runs a ghost from every `..A` node at once, which would take far too long to simulate. But each ghost loops: it first reaches a `Z` after `T` steps, and then again every `T` steps. That is a property of the input, not the rules. So all the ghosts stand on `Z` together at the LCM of their `T`s.
