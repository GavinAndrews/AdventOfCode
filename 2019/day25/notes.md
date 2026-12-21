---
algorithms: intcode, bfs, brute-force, networkx
puzzle: An Intcode text adventure aboard Santa's ship, with rooms, doors and items. The single part finds the items that give the droid the right weight to pass the security checkpoint, and reports the password it is given.
---

An Intcode text adventure. The solution drives the droid by parsing what it prints: each room's name, its doors and its items. It builds a `networkx` graph of the ship as it goes and always walks the shortest path to the nearest door not yet tried. It picks up every item except the five known traps (molten lava, the escape pod, the giant electromagnet, photons and the infinite loop).

With the whole ship mapped, it stands at the Security Checkpoint. For every subset of the 8 items, smallest first (`itertools.combinations`), it drops the rest, steps south onto the pressure-sensitive floor, and picks them back up if it is thrown back. The first subset the floor accepts makes the game print the password. There are only 2⁸ = 256 subsets; here the 155th works.

There is no part 2: the last star comes from having all the others.

The rooms don't sit on a true grid, so the visualisation's map pushes a room further along its door's direction when another already sits there. The page uses only the real input, so it stays in the repo and is left off the site.
