---
algorithms: bfs, hashing, state-space-search
puzzle: A 4 × 4 grid of rooms, entered at the top left, with the vault at the bottom right. Which doors are open depends on an MD5 hash of the passcode and the path so far; part 1 wants the shortest path to the vault, part 2 the length of the longest.
---

Written in Kotlin. A room's four doors (up, down, left, right) are open when the matching one of the first four hex digits of md5(passcode + the path so far) is b–f. So a state is the whole path, not just the room: the same room reached two ways has different doors. A breadth-first search over paths explores them in order of length.

- **Part 1:** the first path to reach the vault is the shortest: `DDRRULRDRD`.
- **Part 2:** keep going, without extending paths that reach the vault. The last to arrive is the longest: 536 steps. The search explores 37,327 paths, and 1,044 of them reach the vault.

`Day17Test.kt` checks the puzzle's three examples (`ihgpwlah`, `kglvqrro`, `ulqzkmiv`) for both parts, and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python with `hashlib`, and checks it against the tests' values.
