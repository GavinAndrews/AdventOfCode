---
algorithms: counting-not-listing, hash-map
puzzle: A polymer grows by inserting an element between every adjacent pair by given rules. Part 1 subtracts the least common element's count from the most common's after 10 steps; part 2 after 40.
---

The polymer doubles in length every step, so keep a `Counter` of adjacent pairs instead. Each rule `AB -> C` turns every `AB` into an `AC` and a `CB`.

Letter counts come from the pairs' first letters, plus the template's last letter. Part 2's 40 steps are as cheap as part 1's 10.
