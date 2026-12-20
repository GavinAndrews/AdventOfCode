import fileinput
import re

import networkx as nx

pipes = nx.Graph()
for line in fileinput.input("input.txt"):
    if line.strip():
        first, *others = map(int, re.findall(r"\d+", line))
        pipes.add_node(first)
        pipes.add_edges_from((first, o) for o in others)

# Part 1: how many programs are in the group that contains program 0?
#
# 1. The pipes make an undirected graph; a group is a connected component.
#
# Part 2: how many groups are there? The number of connected components.

print("Part 1:", len(nx.node_connected_component(pipes, 0)))
print("Part 2:", nx.number_connected_components(pipes))
