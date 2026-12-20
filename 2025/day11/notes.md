---
algorithms: networkx, dynamic-programming, topological-sort, memoisation
---

The devices form a directed acyclic graph. There are far too many paths to list, so count them: `paths(node)` is the sum of `paths(output)`, filled in reverse topological order (or memoised).

Part 2 counts the paths from `svr` that pass through both `fft` and `dac`. In a DAG only one order of the two is possible, so the answer is a product of three path counts: `svr` to the first, the first to the second, and the second to `out`.
