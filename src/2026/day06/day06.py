import fileinput

import networkx as nx

lines = [line.strip() for line in fileinput.input(files="input.txt")]


def build_graph(lines):
    """Each line is 'light-other,other,...'; every connection is an undirected edge."""
    graph = nx.Graph()
    for line in lines:
        light, others = line.split("-")
        for other in others.split(","):
            graph.add_edge(int(light), int(other))
    return graph


def middle_light(graph):
    """The light in the middle of the grid is the one closest to every other light:
    networkx calls that the graph's center (the node with the smallest eccentricity)."""
    (middle,) = nx.center(graph)  # a square grid with an odd side has exactly one middle
    return middle


def unfold(graph):
    """Give every light (x, y) grid coordinates, in some arbitrary orientation.

    The corners are the lights with only two wires. Put one corner at (0, 0) and a
    neighbouring corner (side - 1 steps away) at (side - 1, 0). Path lengths along the
    wires are Manhattan distances, so from a light's distance to each of those two
    corners we can solve for its x and y."""
    side = int(round(graph.number_of_nodes() ** 0.5))
    corners = [light for light, degree in graph.degree if degree == 2]
    origin = corners[0]
    from_origin = nx.single_source_shortest_path_length(graph, origin)
    other = next(c for c in corners if from_origin[c] == side - 1)
    from_other = nx.single_source_shortest_path_length(graph, other)
    coords = {}
    for light in graph:
        d0, d1 = from_origin[light], from_other[light]
        coords[light] = ((d0 - d1 + side - 1) // 2, (d0 + d1 - side + 1) // 2)
    return coords


# The 8 ways to flip and rotate a grid, as (x, y) -> (a*x + b*y, c*x + d*y).
ORIENTATIONS = [
    (sx * a, sx * b, sy * c, sy * d)
    for a, b, c, d in [(1, 0, 0, 1), (0, 1, 1, 0)]  # keep x/y, or swap them
    for sx in (1, -1)  # then optionally mirror each axis
    for sy in (1, -1)
]


def orient(graph, anchors):
    """Flip, rotate and shift the unfolded grid so each anchor light lands on its target.
    Return a function mapping a light ID to its final coordinates."""
    coords = unfold(graph)
    first, first_target = next(iter(anchors.items()))
    for a, b, c, d in ORIENTATIONS:
        def turn(light):
            x, y = coords[light]
            return a * x + b * y, c * x + d * y

        fx, fy = turn(first)
        dx, dy = first_target[0] - fx, first_target[1] - fy

        def place(light, turn=turn, dx=dx, dy=dy):
            x, y = turn(light)
            return x + dx, y + dy

        if all(place(light) == target for light, target in anchors.items()):
            return place
    raise ValueError("no orientation puts the anchor lights where they belong")


def self_test():
    example = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".splitlines()
    assert middle_light(build_graph(example)) == 6
    place = orient(build_graph(example), {1: (11, 20), 2: (10, 22), 3: (12, 20)})
    assert place(7) == (12, 22)
    print("self-test passed")


self_test()

graph = build_graph(lines)
print(graph.number_of_nodes(), "lights,", graph.number_of_edges(), "wires")

# Part 1
print(middle_light(graph))

# Part 2
place = orient(graph, {1: (47, 30), 2: (29, 59), 3: (56, 35)})
x, y = place(2026)
print(f"{x},{y}")
