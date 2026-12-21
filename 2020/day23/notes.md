---
algorithms: simulation, linked-list
puzzle: Cups in a circle are moved by a crab, three at a time, to a destination cup. Part 1 wants the labels after cup 1 following 100 moves; part 2 uses a million cups and ten million moves, and multiplies the two cups after cup 1.
---

Part 1 plays 100 moves on a Python list: take the three cups after the current one, count down to the destination label, and splice them back in after it.

Part 2 has a million cups and ten million moves, where every list splice would cost a million steps. So it uses a linked list of `Node`s, plus a dict from label to node. A move then changes just three `right` pointers, and finding the destination is a dictionary lookup.

The same thing fits in one array, `next[label]`. The visualisation runs part 2 that way in the browser, on an `Int32Array`.
