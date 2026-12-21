---
algorithms: hashing, hash-map
puzzle: An initialisation sequence of steps, each hashed by a small HASH algorithm. Part 1 sums the hashes; part 2 follows the steps to put lenses into 256 boxes and sums their focusing power.
---

The HASH is a running `(h + ord(c)) * 17 % 256`. Part 2 uses it to choose one of 256 boxes, each an ordered list of labelled lenses. Python dicts keep insertion order, which is exactly the replace-in-place, append-if-new behaviour the puzzle describes.
