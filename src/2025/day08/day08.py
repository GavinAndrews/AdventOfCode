import fileinput
from heapq import nsmallest
from itertools import combinations
from math import prod

import networkx as nx

boxes = [tuple(map(int, line.split(","))) for line in fileinput.input(files="input.txt") if line.strip()]

# The puzzle connects the 10 closest pairs in the example and the 1000
# closest in the real input; the example is the 20-box file.
PAIRS = 10 if len(boxes) == 20 else 1000

# Part 1: join the 1000 closest pairs of junction boxes; each group of boxes
# joined directly or indirectly is a circuit. Multiply the sizes of the
# three largest circuits.
#
# 1. Graph: each box is a node, each string of lights an edge. A circuit is
#    then a connected component, which networkx finds directly.
# 2. Which edges: every pair of boxes is a candidate, about 500,000 pairs
#    for 1000 boxes, which is fine to list. Take the PAIRS closest by
#    straight-line distance.
# 3. Compare squared distances (dx*dx + dy*dy + dz*dz). Squaring keeps the
#    order, and stays in exact integers, so no floating point ties or
#    rounding.
# 4. A pair already in the same circuit still uses up one of the 1000
#    connections ("nothing happens", but it counts), so take the 1000
#    closest pairs as they come and add them all as edges. An edge inside a
#    component changes nothing, which is exactly the rule.
# 5. Add every box as a node first, so boxes left on their own are circuits
#    of size 1.
# 6. Sort the component sizes and multiply the top three.


def dist2(pair):
    a, b = pair
    return sum((p - q) ** 2 for p, q in zip(a, b))  # step 3


pairs = list(combinations(boxes, 2))
closest = nsmallest(PAIRS, pairs, key=dist2)  # step 2

G = nx.Graph()
G.add_nodes_from(boxes)  # step 5
G.add_edges_from(closest)  # steps 1, 4

sizes = sorted((len(c) for c in nx.connected_components(G)), reverse=True)
print("Part 1:", prod(sizes[:3]))  # step 6

# Part 2: keep connecting the closest pairs until every box is in one
# circuit. Multiply the X coordinates of the two boxes in the connection
# that finally joins everything.
#
# 1. Connecting pairs closest first, and ignoring any pair already in the
#    same circuit, is exactly Kruskal's algorithm for a minimum spanning
#    tree (MST): the cheapest set of edges that connects every node.
# 2. The connections that actually do something (join two circuits) are the
#    MST's edges, added in increasing order of length. So the last one,
#    the one that makes it a single circuit, is the LONGEST edge in the MST.
# 3. That turns the question into: build the MST of the complete graph
#    (every pair of boxes, weighted by squared distance) and take its
#    heaviest edge. Squared distances give the same MST, since only the
#    order of the weights matters.
# 4. networkx builds the MST; algorithm="kruskal" matches the puzzle's
#    process step for step (any MST algorithm gives the same tree here,
#    because no two distances are equal).
K = nx.Graph()
K.add_weighted_edges_from((a, b, dist2((a, b))) for a, b in pairs)  # step 3
mst = nx.minimum_spanning_tree(K, algorithm="kruskal")  # steps 1, 4
a, b, _ = max(mst.edges(data="weight"), key=lambda e: e[2])  # step 2

print("Part 2:", a[0] * b[0])
