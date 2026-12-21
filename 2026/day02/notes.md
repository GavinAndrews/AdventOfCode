---
algorithms: modular-arithmetic, greedy
puzzle: A robot moves along waypoints that repeat six colours in order, each instruction sending it to the next waypoint of that colour. Part 1 wants the distance a program makes it travel; part 2 rearranges the program so that each step goes as far as possible.
---

The six colours sit round a wheel, so a move to the next colour is `(target - position) % 6` steps, with a full turn of 6 when it is the same colour.

Part 2 may reorder the colours. Taking, at every step, the remaining colour that is furthest ahead round the wheel maximises the distance travelled. Each step can gain at most a full turn, and the greedy choice never closes off a later one.
