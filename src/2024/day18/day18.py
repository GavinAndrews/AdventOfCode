import fileinput

import networkx as nx

falling = [tuple(map(int, line.split(","))) for line in fileinput.input("input.txt") if line.strip()]
SIZE = 71  # coordinates 0..70

# Part 1: after the first 1024 bytes fall, the fewest steps from (0, 0) to
# (70, 70).
#
# 1. The memory space is a grid graph; corrupted cells are removed; the
#    answer is a networkx shortest path length.
#
# Part 2: the first byte that cuts the exit off completely.
#
# 2. More bytes can only make things worse, so binary search on the number
#    of fallen bytes for the first count with no path, and report that
#    byte.


def blocked_after(n):
    g = nx.grid_2d_graph(SIZE, SIZE)
    g.remove_nodes_from(falling[:n])
    return g


print("Part 1:", nx.shortest_path_length(blocked_after(1024), (0, 0), (SIZE - 1, SIZE - 1)))

lo, hi = 1024, len(falling)  # a path exists after lo bytes, and (the puzzle says) not after all of them
while hi - lo > 1:  # step 2
    mid = (lo + hi) // 2
    g = blocked_after(mid)
    if (0, 0) in g and (SIZE - 1, SIZE - 1) in g and nx.has_path(g, (0, 0), (SIZE - 1, SIZE - 1)):
        lo = mid
    else:
        hi = mid
print("Part 2:", ",".join(map(str, falling[hi - 1])))
