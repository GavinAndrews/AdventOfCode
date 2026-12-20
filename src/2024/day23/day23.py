import fileinput

import networkx as nx

lan = nx.Graph(line.strip().split("-") for line in fileinput.input("input.txt") if line.strip())

# Part 1: how many sets of three inter-connected computers include one whose
# name starts with t?
#
# 1. Three computers all connected to each other are a triangle: a clique of
#    size 3. networkx's enumerate_all_cliques lists cliques by size, so take
#    the size-3 ones.
#
# Part 2: the LAN party: the largest set of computers all connected to each
# other (the maximum clique), its names sorted and comma-joined.

triangles = 0
for clique in nx.enumerate_all_cliques(lan):
    if len(clique) > 3:
        break
    if len(clique) == 3 and any(name.startswith("t") for name in clique):
        triangles += 1
print("Part 1:", triangles)
print("Part 2:", ",".join(sorted(max(nx.find_cliques(lan), key=len))))
