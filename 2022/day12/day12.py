import fileinput

import networkx as nx
from networkx import NetworkXNoPath


class Position:
    def __init__(self, x, y, c=None):
        self.x = x
        self.y = y
        self.c = c

    def __str__(self) -> str:
        return f"({self.x} {self.y} {self.c})"

    def __eq__(self, o: object) -> bool:
        return self.x == o.x and self.y == o.y

    def __ne__(self, o: object) -> bool:
        return not __eq__(self, o)

    def __hash__(self) -> int:
        return self.x * 1001 + self.y


lines = list(map(lambda s: s.strip(), fileinput.input(files="input.txt")))

width = len(lines[0])
height = len(lines)

print(f"W={width} H={height}")

start = None
end = None

points = {}

graph = nx.DiGraph()

for y in range(0, height):
    for x in range(0, width):
        c = lines[y][x]
        p = Position(x, y, c)
        points[p] = p
        graph.add_node(p)
        # print(f"{p}")
        if c == "S":
            start = p
        elif c == "E":
            end = p

print(f"Start {start}")
print(f"End {end}")


def elevation(c):
    if c == "S":
        return 1
    elif c == "E":
        return 26
    else:
        return ord(c) - ord('a') + 1


for y in range(0, height):
    for x in range(0, width):
        p = points[Position(x, y)]
        c = p.c
        if c != "E":
            e = elevation(c)
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                dp = Position(x + dx, y + dy)
                if dp in points:
                    dp = points[dp]
                    dc = dp.c
                    if dc != "S":
                        de = elevation(dc)
                        diff = de - e
                        if diff <= 1:
                            graph.add_edge(p, dp)
                            # print(f"{p} {e} -> {dp} {de} {diff}")


def part_1():
    dijlen = nx.shortest_path_length(graph, source=start, target=end)
    print(dijlen)
    return dijlen                                                                                                                                                                


def part_2():
    min_path = None
    for p in points:
        if p.c == "S" or p.c == 'a':
            try:
                dijlen = nx.shortest_path_length(graph, source=p, target=end)
                # print(f"{p} {dijlen}")
                if min_path is None or dijlen < min_path:
                    min_path = dijlen
            except NetworkXNoPath:
                pass
    print(min_path)
    return min_path


assert part_1() == 420
assert part_2() == 414
