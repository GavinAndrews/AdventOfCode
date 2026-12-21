---
algorithms: networkx, dynamic-programming
puzzle: A topographic map of heights 0 to 9, where trails climb one at a time. Part 1 sums the number of 9s each trailhead can reach; part 2 sums the number of distinct trails.
---

Build a directed graph with an edge from each cell to each neighbour exactly one higher. A trailhead's score is the number of 9s among its descendants. Its rating, for part 2, is the number of distinct trails: a pass over the heights from 9 down to 0 gives each cell the sum of its uphill neighbours' counts.
