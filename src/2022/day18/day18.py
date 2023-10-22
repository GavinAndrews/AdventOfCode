import networkx as nx

with open("input.txt", "r") as f:
    lava = [tuple(int(n) for n in line.strip().split(",")) for line in f.readlines()]

world = nx.grid_graph(dim=[range(-1, 22)] * 3)
part1 = sum(1 for __ in nx.edge_boundary(world, lava))
print(part1)

voids = world.copy()
voids.remove_nodes_from(lava)
steam = nx.node_connected_component(voids, (-1, -1, -1))
part2 = sum(1 for __ in nx.edge_boundary(world, steam))
print(part2)
