import fileinput
import itertools

import networkx as nx

graph = nx.Graph()
for line in fileinput.input("input.txt"):
    if line.strip():
        places, distance = line.split(" = ")
        a, b = places.split(" to ")
        graph.add_edge(a, b, weight=int(distance))

# Part 1: the shortest route that visits every location exactly once (start
# and end anywhere).
#
# 1. This is a travelling-salesman path, but there are only 8 locations, so
#    trying all 8! = 40,320 orders is instant. The input gives a distance
#    for every pair, so every order is a possible route.
# 2. A route and its reverse are the same length, so only orders whose first
#    place sorts before their last are tried.

def length(route):
    return sum(graph[a][b]["weight"] for a, b in itertools.pairwise(route))


routes = [r for r in itertools.permutations(graph.nodes) if r[0] < r[-1]]  # step 2
lengths = [length(r) for r in routes]
print("Part 1:", min(lengths))

# Part 2: the longest such route. Same search, the other end.

print("Part 2:", max(lengths))
