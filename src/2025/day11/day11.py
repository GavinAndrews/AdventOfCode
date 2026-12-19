import fileinput

import networkx as nx

# Each line "bbb: ddd eee" is a device and the devices its outputs feed.
G = nx.DiGraph()
for line in fileinput.input("input.txt"):
    if line.strip():
        device, outputs = line.split(":")
        G.add_edges_from((device, o) for o in outputs.split())

# Part 1: count the different paths from "you" to "out".
#
# 1. Devices are nodes and outputs are edges: a directed graph. Listing
#    every path (nx.all_simple_paths) would work on the example, but the
#    number of paths can grow exponentially with the graph's size, so count
#    them without listing them.
# 2. Data can't go backwards and the path count is finite, so the graph
#    must have no cycles (a cycle would give endlessly many paths). Check it:
#    it's a DAG.
# 3. In a DAG, the paths from a node to "out" are its paths through each
#    output, so
#        paths(node) = sum of paths(o) over its outputs o,  paths(out) = 1.
#    A node that can't reach "out" gets 0.
# 4. Work through the nodes in reverse topological order (every node after
#    all the nodes its outputs lead to), so each paths(o) is ready when it's
#    needed. Each edge is used once: linear time, however many paths there
#    are.

assert nx.is_directed_acyclic_graph(G)  # step 2


def count_paths(source, target):
    paths = {target: 1}
    for node in reversed(list(nx.topological_sort(G))):  # step 4
        if node != target:
            paths[node] = sum(paths[o] for o in G.successors(node))  # step 3
    return paths.get(source, 0)


print("Part 1:", count_paths("you", "out"))

# Part 2: count the paths from "svr" to "out" that visit both "dac" and
# "fft", in either order.
#
# 1. Split each such path at the two special devices. A path visiting dac
#    then fft is a path svr -> dac, then dac -> fft, then fft -> out, and any
#    choice of the three pieces joins up into one such path. So there are
#        paths(svr, dac) * paths(dac, fft) * paths(fft, out)
#    of them, and the same with dac and fft swapped for the other order.
# 2. The pieces can't share a device and loop back, because the graph has
#    no cycles (part 1, step 2), so every joined path is a genuine path.
# 3. For the same reason, at most one order is possible: if dac can reach
#    fft, fft can't reach dac. The other product is simply 0, so adding both
#    is safe and doesn't need to know which order the input uses.
#    (In the real input the order is fft first, then dac.)
# 5. The part 2 example is in test2.txt; part 1 prints 0 on it, as it has no
#    "you".
# 4. Each count_paths call is linear, so this is six quick passes.


def paths_via(source, a, b, target):
    return count_paths(source, a) * count_paths(a, b) * count_paths(b, target)  # step 1


print("Part 2:", paths_via("svr", "dac", "fft", "out") + paths_via("svr", "fft", "dac", "out"))  # step 3
