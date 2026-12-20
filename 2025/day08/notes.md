---
algorithms: union-find, networkx, connected-components, sorting
---

Every pair of junction boxes is a candidate connection, about 500,000 pairs, sorted by squared distance (exact integers, so there are no ties from rounding).

Part 1 joins the 1000 closest pairs and multiplies the three largest connected components.

Part 2 keeps joining, closest first, until everything is one circuit. That is Kruskal's algorithm, and the answer comes from the last pair that merged two circuits.
