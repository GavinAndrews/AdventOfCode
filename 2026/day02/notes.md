---
algorithms: modular-arithmetic, greedy
---

The six colours sit round a wheel, so a move to the next colour is `(target - position) % 6` steps, with a full turn of 6 when it is the same colour.

Part 2 may reorder the colours. Taking, at every step, the remaining colour that is furthest ahead round the wheel maximises the distance travelled. Each step can gain at most a full turn, and the greedy choice never closes off a later one.
