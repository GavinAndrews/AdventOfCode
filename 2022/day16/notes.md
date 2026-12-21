---
algorithms: bfs, dfs, bit-manipulation, state-space-search
puzzle: Valves with flow rates are joined by tunnels, and opening one takes a minute. Part 1 wants the most pressure released in 30 minutes; part 2 works with an elephant for 26 minutes.
---

Only about 15 of the valves have any flow; the rest are corridors. A breadth-first search from `AA` and from each flowing valve gives the minutes between every pair that matters.

A depth-first search then walks every order of opening the flowing valves that fits in the time. Each step goes to an unopened valve, at a cost of the distance plus one minute, and that valve releases its flow for every minute left. The deadline keeps this to tens of thousands of routes. For each set of opened valves (a bitmask) it records the best pressure any route achieves and that route. Every partial route counts, since you can stop and wait.

- **Part 1:** 30 minutes alone, so the best entry in the table.
- **Part 2:** you and an elephant each have 26 minutes and never open the same valve. The answer is the best `best[A] + best[B]` with `A & B == 0`, from one table. With the sets sorted best first, the inner loop stops as soon as no pair left can beat the best so far.

Both parts run in about half a second.
