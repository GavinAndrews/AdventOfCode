---
algorithms: parsing, constraint-propagation, intervals
---

The input has three sections, parsed with a small state machine: the rules (each two ranges), your ticket, and the nearby tickets.

**Part 1** adds up the nearby values that fit no rule, and drops any ticket that holds one.

**Part 2** works out which rule goes with which position. The solution states it as a constraint problem for **z3**: an integer position per rule, all distinct, and an implication that if rule `r` is at position `i`, every valid ticket's value at `i` fits `r`. z3 finds the assignment, and the answer multiplies your ticket's six `departure` fields.

The possibility table has a staircase shape: one rule fits 1 position, the next 2, and so on up to 20. So plain elimination settles every field in 20 rounds, and that is what the visualisation shows. (z3 doesn't import in this `.venv`, so the visualisation's build uses elimination.)
