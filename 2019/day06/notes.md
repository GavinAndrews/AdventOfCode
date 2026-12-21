---
algorithms: trees
puzzle: A map of orbits, A)B meaning B orbits A, forms a tree around COM. Part 1 counts every direct and indirect orbit; part 2 wants the fewest orbital transfers from YOU to the object SAN orbits.
---

Each line of the map, `A)B`, says B orbits A, so the map is a tree with COM at the root. The solution builds it with `treelib`, level by level from the root.

- **Part 1:** every object orbits everything on its path up to COM, directly or indirectly. So the checksum is the sum of every node's depth.
- **Part 2:** walk up from YOU (`rsearch`) to the first ancestor that SAN is also under: the nearest object both orbit. The transfers are the two depths below it, less one each, because the route runs between the objects YOU and SAN orbit, not YOU and SAN themselves.

The map is 1,070 objects, up to 282 orbits deep. The page draws it as a radial tree, with COM in the middle and each ring one orbit further out. On it the route climbs 219 steps to the common ancestor, then goes down 85.

`day06Test.py` imported from `src.day06`, a path left over from an older layout; it now imports locally, and all 4 tests pass. The main ran only part 1. It now checks the puzzle's two examples (`test.txt`, `test2.txt`), then prints both parts. Building the tree takes about 10 seconds, because `find_roots` scans all the relations at every level.
