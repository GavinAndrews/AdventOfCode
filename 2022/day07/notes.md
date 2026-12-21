---
algorithms: trees, parsing
puzzle: A terminal session of cd and ls commands explores a filesystem. Part 1 sums the sizes of directories of at most 100,000; part 2 finds the smallest directory to delete to free enough space.
---

Replay the terminal session to build the directory tree: `cd` moves a current-path pointer, and `ls` output adds files and directories. The original uses treelib for the tree. A directory's size is its own files plus its subdirectories, worked out recursively.

- Part 1 adds the sizes of every directory up to 100,000.
- Part 2 deletes the smallest directory that frees enough space for the update.
