---
algorithms: bfs, networkx, binary-search
puzzle: Bytes fall onto a 71 × 71 memory grid and corrupt their squares. Part 1 wants the fewest steps across after 1024 bytes; part 2 the first byte that cuts the way off.
---

Part 1: the memory is a grid graph with the corrupted cells removed, and the answer is its shortest path length.

Part 2: more fallen bytes can only make things worse. Binary search on the number of fallen bytes finds the first count that leaves no path.
