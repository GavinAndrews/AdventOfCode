---
algorithms: linked-list, modular-arithmetic
---

Keep the numbers as `(original index, value)` pairs in a list. Moving a number means finding it, popping it, and inserting it at `(position + value) mod (n - 1)`. The modulus is `n - 1` because the moving number isn't in the ring while it moves.

Part 2 multiplies every value by a large key and mixes 10 times, and the modulus keeps each move cheap.
