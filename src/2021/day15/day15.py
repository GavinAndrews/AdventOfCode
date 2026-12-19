import fileinput

import networkx as nx

risk = [list(map(int, line.strip())) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: find the path from the top left to the bottom right, moving up,
# down, left or right, with the lowest total risk. Each position adds its
# risk when it is entered; the start is never entered, so it adds nothing.
#
# 1. This is a shortest path problem. Positions are nodes; each move from a
#    position to a neighbour is an edge, weighted by the risk of the
#    neighbour, because that is what entering it costs.
# 2. The weight belongs to the position being entered, so a move costs
#    different amounts in the two directions: going from a 1 into a 9 costs
#    9, coming back costs 1. That makes it a directed graph, with an edge
#    each way between neighbours.
# 3. Weights are positive and differ, so a plain breadth-first search won't
#    do; Dijkstra's algorithm will. networkx's dijkstra_path_length runs it.
# 4. The start's own risk never appears: it is only ever the "from" end of an
#    edge, and only the "to" end is charged.
# 5. The paths can wander up and left as well as down and right, so it isn't
#    enough to only look at moves towards the goal (dynamic programming over
#    right and down moves can miss the best path; on the real input it
#    gives 557 instead of 540).


def grid_graph(risk):
    h, w = len(risk), len(risk[0])
    G = nx.DiGraph()
    for y in range(h):
        for x in range(w):
            for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= a < w and 0 <= b < h:
                    G.add_edge((x, y), (a, b), weight=risk[b][a])  # steps 1, 2
    return G


def lowest_risk(risk):
    G = grid_graph(risk)
    end = (len(risk[0]) - 1, len(risk) - 1)
    return nx.dijkstra_path_length(G, (0, 0), end)  # steps 3, 4


print("Part 1:", lowest_risk(risk))

# Part 2: the real cave is the map repeated 5 times across and 5 times
# down. Each tile one step right or down adds 1 to every risk, wrapping
# 9 back round to 1.
#
# 6. The tile tx across and ty down adds tx + ty to the original risk r.
#    Wrapping 10 to 1 (not 0) is arithmetic mod 9 shifted by one:
#        (r + tx + ty - 1) % 9 + 1
#    which leaves 1..9 alone and sends 10 to 1, 11 to 2 and so on.
# 7. Then it's the same problem on a 500 x 500 grid: 250,000 nodes and about
#    a million edges. Dijkstra is O(E log V), so that's still only a few
#    seconds, most of it building the networkx graph.


def full_map(risk, times=5):
    h, w = len(risk), len(risk[0])
    return [[(risk[y % h][x % w] + x // w + y // h - 1) % 9 + 1 for x in range(w * times)]
            for y in range(h * times)]  # step 6


print("Part 2:", lowest_risk(full_map(risk)))
