---
algorithms: networkx, min-cut, connected-components
puzzle: Components are joined by wires into one graph. The single part finds the three wires whose cutting splits it in two, and multiplies the two groups' sizes.
---

Three wires split the components into two groups, so those three wires are a minimum edge cut of the graph: no smaller set of edges splits it. networkx's Stoer-Wagner algorithm finds a minimum cut and its two sides directly; the solution checks the cut is 3 wires, and multiplies the sides' sizes.

The main checks the puzzle's example (`test.txt`: 54).
