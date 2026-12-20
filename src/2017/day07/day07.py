import fileinput
import re
from collections import Counter

import networkx as nx

tower = nx.DiGraph()
weight = {}
for line in fileinput.input("input.txt"):
    if line.strip():
        name, w, *above = re.findall(r"\w+", line)
        weight[name] = int(w)
        tower.add_node(name)
        tower.add_edges_from((name, child) for child in above)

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

bottom = next(n for n, d in tower.in_degree() if d == 0)
print("Part 1:", bottom)

total = {}
for n in reversed(list(nx.topological_sort(tower))):  # step 2: children before parents
    total[n] = weight[n] + sum(total[c] for c in tower.successors(n))

for n in reversed(list(nx.topological_sort(tower))):  # step 3: deepest first
    counts = Counter(total[c] for c in tower.successors(n))
    if len(counts) > 1:
        (good, _), (bad, _) = counts.most_common()
        odd = next(c for c in tower.successors(n) if total[c] == bad)
        print("Part 2:", weight[odd] + good - bad)
        break
