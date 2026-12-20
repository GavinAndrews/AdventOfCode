---
algorithms: counting-not-listing, hash-map
---

The polymer doubles in length every step, so keep a `Counter` of adjacent pairs instead. Each rule `AB -> C` turns every `AB` into an `AC` and a `CB`.

Letter counts come from the pairs' first letters, plus the template's last letter. Part 2's 40 steps are as cheap as part 1's 10.
