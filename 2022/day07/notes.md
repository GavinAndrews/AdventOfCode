---
algorithms: trees, parsing
---

Replay the terminal session to build the directory tree: `cd` moves a current-path pointer, and `ls` output adds files and directories. The original uses treelib for the tree. A directory's size is its own files plus its subdirectories, worked out recursively.

- Part 1 adds the sizes of every directory up to 100,000.
- Part 2 deletes the smallest directory that frees enough space for the update.
