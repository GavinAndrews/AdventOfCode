import fileinput
from itertools import chain

import networkx as nx

fname = "input.txt"
#fname = "example1.txt"
#fname = "example2.txt"

lines = list(map(lambda s: s.strip(), fileinput.input(files=fname)))

graph = nx.DiGraph()

for l in lines:
    print(l)
    parts = l.split(" contain ")
    from_bags = "-".join(parts[0].split(" ")[:-1])
    parts2 = parts[1].split(", ")
    bags = []
    for p in parts2:
        if p == "no other bags.":
            continue
        p = p.replace(".", "")
        p2 = p.split(" ")
        p3 = int(p2[0])
        p4 = "-".join(p2[1:-1])
        p5 = (p3, p4)
        bags.append(p5)
    print(f"from {from_bags} to {bags}")

    graph.add_node(from_bags)
    for e in bags:
        graph.add_edge(from_bags, e[1], count=e[0])

print(list(graph.predecessors('shiny-gold')))

part1 = False

if part1:
    *n, _ = zip(*(nx.edge_dfs(graph, 'shiny-gold', orientation='reverse')))
    all_predecessors_and_self = set(chain.from_iterable(n))
    print(all_predecessors_and_self)
    print(len(all_predecessors_and_self) - 1)


def cost(node):
    total = 1
    edges_from_here = graph.out_edges(node)
    for e in edges_from_here:
        print(graph.edges[e]["count"])
        total = total + graph.edges[e]["count"] * cost(e[1])
    return total


print(cost("shiny-gold")-1)
