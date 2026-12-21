---
algorithms: networkx, bfs, hash-map, grid, brute-force
puzzle: Square image tiles have been rotated and flipped at random, and edges match between neighbours. Part 1 multiplies the corner tiles' IDs; part 2 assembles the image, finds the sea monsters in it and counts the rough water left.
---

Every tile's four edges go into a dict, each edge stored both ways round, mapping to the tiles that have it. A networkx graph joins tiles that share an edge.

- **Part 1:** each inner edge matches exactly one other tile, so the corners are the nodes of degree 2, and part 1 multiplies their IDs.
- **Part 2, assembly:** take a corner and rotate it until its matched edges face right and down. Walk the graph breadth-first from it (`nx.bfs_edges`), placing each new tile beside its neighbour and rotating or flipping it (8 ways, with numpy's `rot90` and `fliplr`) until the shared edges line up.
- **Part 2, monsters:** strip the borders and join the insides with `vstack` and `hstack`. Slide the sea monster's three-line pattern over each of the picture's 8 orientations; the roughness is the `#` count minus 15 cells per monster.

`day20.py` uses `click` and `boltons`, which aren't installed here. The visualisation's build re-solves the day, filling the grid row by row instead of breadth-first.
