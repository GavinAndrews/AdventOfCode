import fileinput
import re
from collections import Counter

import networkx as nx

# Part 1: the name of the program at the bottom of the tower.
#
# 1. Each line names a program and the programs standing on it: edges from
#    holder to held. The bottom one is the only program nobody holds: the
#    one node with no incoming edge (networkx: the root of the tree).
#
# Part 2: exactly one program has the wrong weight. What should it weigh?
#
# 2. A program's total is its own weight plus everything it holds. Every
#    program's children must have equal totals.
# 3. Go from the bottom up: the deepest program whose children disagree is
#    where the fault is. Among its children the odd one out (the total that
#    appears once) is the wrong program, and it is off by the difference
#    from the others' total. (Deepest first, because an error makes every
#    program below it unbalanced too.)

def read_tower(path):
    tower = nx.DiGraph()
    weight = {}
    for line in fileinput.input(path):
        if line.strip():
            name, w, *above = re.findall(r"\w+", line)
            weight[name] = int(w)
            tower.add_node(name)
            tower.add_edges_from((name, child) for child in above)
    return tower, weight


def part1(tower):
    return next(n for n, d in tower.in_degree() if d == 0)


def totals(tower, weight):
    total = {}
    for n in reversed(list(nx.topological_sort(tower))):  # step 2: children before parents
        total[n] = weight[n] + sum(total[c] for c in tower.successors(n))
    return total


def part2(tower, weight):
    """(the corrected weight, the wrong program, its parent)."""
    total = totals(tower, weight)
    for n in reversed(list(nx.topological_sort(tower))):  # step 3: deepest first
        counts = Counter(total[c] for c in tower.successors(n))
        if len(counts) > 1:
            (good, _), (bad, _) = counts.most_common()
            odd = next(c for c in tower.successors(n) if total[c] == bad)
            return weight[odd] + good - bad, odd, n


if __name__ == '__main__':
    t, w = read_tower("test.txt")
    assert part1(t) == "tknk" and part2(t, w)[:2] == (60, "ugml")
    t, w = read_tower("input.txt")
    print("Part 1:", part1(t))
    print("Part 2:", part2(t, w)[0])
