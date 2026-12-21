---
algorithms: simulation, cycle-detection
puzzle: Rocks of five shapes fall into a narrow chamber, pushed left and right by jets of gas. Part 1 wants the tower's height after 2,022 rocks; part 2 after a trillion.
---

Drop the rocks with the jets pushing them, in a set of occupied cells. Part 1 is 2022 rocks.

Part 2 is a trillion rocks. Cache the rock count and height under the key (which rock, position in the jet pattern). When a key comes round again and the rocks still to drop are a whole number of those repeats, the height grows by the same amount each repeat. So multiply it out, with no remainder to simulate.
