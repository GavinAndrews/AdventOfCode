import networkx as nx

# Part 1: the components and the wires between them form one graph. Cutting
# exactly three wires splits it into two groups. What is the product of the
# two groups' sizes?
#
# 1. Three wires holding two halves together are a minimum edge cut of the
#    graph. networkx's Stoer-Wagner algorithm finds a minimum cut directly,
#    and returns its weight (3 here, with every wire weighing 1) and the two
#    sides.
#
# Part 2 is the closing star.


def read(path):
    g = nx.Graph()
    for line in open(path):
        if line.strip():
            name, others = line.split(":")
            for other in others.split():
                g.add_edge(name.strip(), other)
    return g


def solve(path):
    cut, (a, b) = nx.stoer_wagner(read(path))  # step 1
    assert cut == 3
    return len(a) * len(b)


if __name__ == '__main__':
    assert solve("test.txt") == 54
    print("Part 1:", solve("input.txt"))
