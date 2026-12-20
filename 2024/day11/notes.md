---
algorithms: counting-not-listing, hash-map
---

Each blink, every stone follows the first rule that applies: 0 becomes 1, an even-length number splits in two, and anything else is multiplied by 2024.

The order of the stones never matters and the same numbers keep coming up, so keep a count per number instead of a list. 75 blinks then take a few thousand distinct numbers, not 10^14 stones.
