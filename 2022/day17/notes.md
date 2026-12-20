---
algorithms: simulation, cycle-detection
---

Drop the rocks with the jets pushing them, in a set of occupied cells. Part 1 is 2022 rocks.

Part 2 is a trillion rocks. Cache the rock count and height under the key (which rock, position in the jet pattern). When a key comes round again and the rocks still to drop are a whole number of those repeats, the height grows by the same amount each repeat. So multiply it out, with no remainder to simulate.
