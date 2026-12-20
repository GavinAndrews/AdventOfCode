import fileinput

numbers = list(map(int, "".join(fileinput.input("input.txt")).split()))

# Part 1: the sum of all metadata entries in the tree.
#
# 1. A node is: number of children, number of metadata entries, the
#    children (each a node, recursively), then the metadata. Read it with a
#    recursive function that returns where it stopped.
#
# Part 2: the value of the root node. A leaf's value is the sum of its
# metadata; otherwise each metadata entry k picks child k (1-based, missing
# children count 0) and the values of those are added up.


def read(i):
    """Read the node starting at numbers[i]; return (end index, metadata sum, value)."""
    n_children, n_meta = numbers[i], numbers[i + 1]
    i += 2
    total, child_values = 0, []
    for _ in range(n_children):
        i, t, v = read(i)
        total += t
        child_values.append(v)
    meta = numbers[i:i + n_meta]
    if n_children:
        value = sum(child_values[k - 1] for k in meta if 1 <= k <= n_children)
    else:
        value = sum(meta)
    return i + n_meta, total + sum(meta), value


_, metadata, root = read(0)
print("Part 1:", metadata)
print("Part 2:", root)
