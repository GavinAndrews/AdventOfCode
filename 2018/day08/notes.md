---
algorithms: recursion, recursive-descent, trees, parsing
puzzle: A licence file is a list of numbers encoding a tree: each node gives its child and metadata counts, then its children, then its metadata. Part 1 adds up all the metadata; part 2 wants the root's value, where metadata entries pick out children.
---

The licence is a tree written out depth-first. Each node is a header (child count, metadata count), then its children, then its metadata. One recursive function reads a node starting at index *i* and returns where it ends, together with the node's metadata total and its value.

- **Part 1:** the sum of every metadata entry.
- **Part 2:** the root's value. A leaf's value is its metadata sum. A node with children adds up the values of the children its metadata entries name (1-based). A child named twice counts twice, and an entry with no such child counts nothing. Here only 106 of the 1,768 nodes feed the root's value.

The solution used to run at module level on a global list. `read` now takes the numbers as an argument, and the main checks the puzzle's example (`test.txt`: 138 and 66) first.
