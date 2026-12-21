---
algorithms: travelling-salesman, permutations, brute-force, networkx
puzzle: Santa must visit every one of a handful of locations exactly once, starting and ending anywhere, given the distance between each pair. Part 1 asks for the shortest such route; part 2 for the longest.
---

Written in Python, with networkx holding the distances. This is a travelling salesman path (start and finish anywhere), but there are only 8 places.

1. The input gives a distance for every pair, so every order of the places is a possible route: 8! = 40,320 of them.
2. A route and its reverse are the same length, so only orders whose first place sorts before their last are tried: 20,160.
3. Both parts come from the same list: its minimum and its maximum.

- **Part 1:** the shortest route is 207, from Norrath to Tristram.
- **Part 2:** the longest is 804, from Straylight to Tambi.

The puzzle's three-city example (605 and 982) is now in `test.txt`, and `day09.py` checks it.
