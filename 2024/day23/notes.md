---
algorithms: networkx, max-clique
puzzle: A network map of computers connected in pairs. Part 1 counts the triangles that include a computer starting with t; part 2 finds the largest group all connected to one another.
---

Three computers all connected to each other form a clique of size 3, and networkx's `enumerate_all_cliques` lists them. Part 1 counts those with a `t...` member. The LAN party in part 2 is the maximum clique, from `find_cliques`.
