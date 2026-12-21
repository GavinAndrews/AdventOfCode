---
algorithms: branch-and-bound, dfs
puzzle: Blueprints give the costs of robots that mine ore, clay, obsidian and geodes. Part 1 sums quality levels from the most geodes in 24 minutes; part 2 multiplies the best for the first three blueprints in 32 minutes.
---

Each blueprint is a depth-first search for the most geodes in the time. Three ideas keep it small:

- **Branch on the next robot, not on each minute:** wait, collecting, until the next robot is affordable, then build it. A robot whose material nothing mines yet is never chosen.
- **Cap the robots:** never have more of a kind than any recipe can spend in a minute, because the factory builds only one robot a minute. Stop once the stock covers every minute left as well.
- **Bound:** a geode robot built at minute `t` is credited with all `T - t` geodes at once. Even one more geode robot every remaining minute adds at most `left × (left - 1) / 2`, so a branch that cannot beat the best so far is dropped. Trying geode robots first finds a good answer early.

Part 1 sums `id × best` over the blueprints in 24 minutes. Part 2 multiplies the best of the first three in 32 minutes. Both take about 7 seconds.
