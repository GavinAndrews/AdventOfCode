---
algorithms: networkx, parsing, dfs, memoisation, trees
---

Each rule says what one colour of bag must hold, so the rules form a directed acyclic graph. The solution parses them with string splits into a `networkx` `DiGraph`, with an edge from each bag to every bag it holds and the count on the edge.

- **Part 1:** every colour that can end up holding shiny gold, which are its ancestors in the graph. The solution walks the edges backwards from shiny gold with `nx.edge_dfs(graph, 'shiny-gold', orientation='reverse')` and counts the distinct nodes it meets, less shiny gold itself. That branch sits behind `part1 = False` in the file as committed.
- **Part 2:** a recursive `cost(node)`: 1 for the bag, plus the count times `cost` of each bag inside it. The answer is `cost('shiny-gold') - 1`. The graph has no cycles, so the recursion ends, and the sub-graph below shiny gold is small (22 colours), so it needs no memoising.
