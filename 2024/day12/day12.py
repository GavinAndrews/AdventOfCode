import fileinput

import networkx as nx

grid = {(r, c): ch for r, line in enumerate(fileinput.input("input.txt")) for c, ch in enumerate(line.strip())}

# Part 1: the total fencing price: area x perimeter for every region.
#
# 1. A region is a connected group of same-letter plots (networkx connected
#    components of the plot graph).
# 2. The perimeter counts each plot side that faces a different region (or
#    the edge of the map).
#
# Part 2: area x number of sides instead of perimeter.
#
# 3. A polygon has as many sides as corners. Count corners plot by plot:
#    for each of the plot's four corners, look at the two neighbours along
#    it (say up and right) and the diagonal between them. It is an outside
#    corner if neither neighbour is in the region, and an inside corner if
#    both are but the diagonal isn't.

plots = nx.Graph()
plots.add_nodes_from(grid)
for (r, c), ch in grid.items():
    for q in ((r + 1, c), (r, c + 1)):
        if grid.get(q) == ch:
            plots.add_edge((r, c), q)

price = discount = 0
for region in nx.connected_components(plots):  # step 1
    perimeter = sum(4 - plots.degree(p) for p in region)  # step 2
    corners = 0
    for r, c in region:  # step 3
        for dr, dc in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
            a, b, diag = (r + dr, c) in region, (r, c + dc) in region, (r + dr, c + dc) in region
            corners += (not a and not b) or (a and b and not diag)
    price += len(region) * perimeter
    discount += len(region) * corners
print("Part 1:", price)
print("Part 2:", discount)
