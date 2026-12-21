---
algorithms: networkx, dynamic-programming, topological-sort, memoisation
puzzle: Devices in a server rack feed data forward to other devices. Part 1 counts the paths from you to out; part 2 the paths from svr to out that visit both dac and fft.
---

The devices form a directed acyclic graph. There are far too many paths to list, so count them: `paths(node)` is the sum of `paths(output)`, filled in reverse topological order (or memoised).

Part 2 counts the paths from `svr` that pass through both `fft` and `dac`. In a DAG only one order of the two is possible, so the answer is a product of three path counts: `svr` to the first, the first to the second, and the second to `out`.
