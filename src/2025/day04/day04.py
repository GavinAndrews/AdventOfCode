import fileinput

import networkx as nx

grid = [line.strip() for line in fileinput.input(files="input.txt") if line.strip()]

# Part 1: count the rolls of paper (@) with fewer than four rolls among their
# eight neighbours.
#
# 1. Treat it as a graph: each roll is a node, and two rolls are joined by an
#    edge when they touch, including diagonally (row and column each differ
#    by at most 1).
# 2. "Rolls among the eight neighbours" is then the node's degree, so the
#    accessible rolls are the nodes with degree < 4.
# 3. Building the edges: for each roll, look at the four neighbours that come
#    after it in reading order (right, and the three below). Each touching
#    pair is found exactly once that way; the other four directions are the
#    same pairs seen from the other end. nx.Graph would ignore a duplicate
#    edge anyway.
# 4. Add every roll as a node first, so a roll with no neighbours at all
#    is still in the graph (with degree 0, and accessible).
rolls = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"}

G = nx.Graph()
G.add_nodes_from(rolls)  # step 4
for r, c in rolls:
    for dr, dc in ((0, 1), (1, -1), (1, 0), (1, 1)):  # step 3
        if (r + dr, c + dc) in rolls:
            G.add_edge((r, c), (r + dr, c + dc))  # step 1

print("Part 1:", sum(1 for _, degree in G.degree if degree < 4))  # step 2

# Part 2: keep removing accessible rolls (which may make more accessible)
# until none are left to remove; count how many go in total.
#
# 1. Removing a roll deletes its node, which lowers its neighbours' degrees
#    by one, so a neighbour can drop below 4 and become removable too.
#    Degrees only ever go down, so once a roll is removable it stays
#    removable: the order of removal makes no difference to what is left.
# 2. What is left at the end is the largest set of rolls in which every roll
#    still has at least 4 neighbours inside the set. In graph terms that is
#    the 4-core of G, the result of repeatedly deleting nodes of degree < 4.
#    nx.k_core(G, 4) computes exactly that.
# 3. So the number removed is the total number of rolls minus the size of
#    the 4-core.
# 4. The puzzle shows the removal in rounds (13, 12, 7, ...), but that is
#    only one order; by step 1 any order ends in the same place, and the
#    k-core does it in one go (networkx peels nodes in linear time).
core = nx.k_core(G, 4)  # step 2

print("Part 2:", G.number_of_nodes() - core.number_of_nodes())  # step 3
