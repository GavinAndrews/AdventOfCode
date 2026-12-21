---
algorithms: intervals, recursive-descent
puzzle: Workflows of rules sort parts with ratings x, m, a and s. Part 1 sums the ratings of accepted parts; part 2 counts every combination of ratings from 1 to 4000 that would be accepted.
---

Part 1 sends each part through the workflows from `in`: the first rule that passes says where to go next, until A or R.

Part 2 sends a whole box of ratings instead, 1 to 4000 in each of `x`, `m`, `a` and `s`. Each rule cuts the box in two: the part that passes goes to the rule's target, and the rest goes on to the next rule. The answer is the sum of the volumes of the boxes that reach A.
