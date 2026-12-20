import fileinput
import re

import networkx as nx

# Part 1: how many programs are in the group that contains program 0?
#
# 1. The pipes make an undirected graph; a group is a connected component.
#
# Part 2: how many groups are there? The number of connected components.

def read_pipes(path):
    pipes = nx.Graph()
    for line in fileinput.input(path):
        if line.strip():
            first, *others = map(int, re.findall(r"\d+", line))
            pipes.add_node(first)
            pipes.add_edges_from((first, o) for o in others)
    return pipes


def part1(pipes):
    return len(nx.node_connected_component(pipes, 0))


def part2(pipes):
    return nx.number_connected_components(pipes)


if __name__ == '__main__':
    example = read_pipes("test.txt")
    assert (part1(example), part2(example)) == (6, 2)
    pipes = read_pipes("input.txt")
    print("Part 1:", part1(pipes))
    print("Part 2:", part2(pipes))
