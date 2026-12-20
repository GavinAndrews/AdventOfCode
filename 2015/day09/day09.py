import fileinput
import itertools

import networkx as nx



def read_graph(name):
    graph = nx.Graph()
    for line in fileinput.input(name):
        if line.strip():
            places, distance = line.split(" = ")
            a, b = places.split(" to ")
            graph.add_edge(a, b, weight=int(distance))
    return graph

# Part 1: the shortest route that visits every location exactly once (start
# and end anywhere).
#
# 1. This is a travelling-salesman path, but there are only 8 locations, so
#    trying all 8! = 40,320 orders is instant. The input gives a distance
#    for every pair, so every order is a possible route.
# 2. A route and its reverse are the same length, so only orders whose first
#    place sorts before their last are tried.

def length(graph, route):
    return sum(graph[a][b]["weight"] for a, b in itertools.pairwise(route))


def routes(graph):
    """Every route, one direction only, with its length."""
    return [(length(graph, r), r) for r in itertools.permutations(graph.nodes) if r[0] < r[-1]]  # step 2


# Part 2: the longest such route. Same search, the other end.

if __name__ == '__main__':
    example = routes(read_graph("test.txt"))
    assert min(example)[0] == 605 and max(example)[0] == 982
    all_routes = routes(read_graph("input.txt"))
    print("Part 1:", min(all_routes)[0])
    print("Part 2:", max(all_routes)[0])
