import fileinput
from collections import defaultdict
from functools import cache

links = defaultdict(set)
for line in fileinput.input("input.txt"):
    if line.strip():
        a, b = line.strip().split("-")
        links[a].add(b)
        links[b].add(a)

# Part 1: the number of paths from start to end that visit each small
# (lower-case) cave at most once. Big (upper-case) caves can be revisited.
#
# 1. The input is an undirected graph: keep, for each cave, the set of
#    caves it joins. (networkx could hold the graph, but none of its
#    path functions knows the small/big cave rule, so a dict is enough.)
# 2. Count paths recursively: paths(cave, seen) is the number of ways to
#    get from cave to end without re-entering a small cave in seen. At end
#    there is exactly one way (stop); otherwise add up over the neighbours,
#    adding a small neighbour to seen when we step into it.
# 3. Walking only ever needs the set of small caves seen, not the order, so
#    the counts can be cached on (cave, seen). Big caves never join each
#    other (in the examples and the input), else a path could loop between
#    them for ever; the assert checks that.
# 4. start is small and in seen from the beginning, so no path returns to it.

assert not any(a.isupper() and b.isupper() for a in links for b in links[a])  # step 3


@cache
def paths(cave, seen, spare_visit=False):
    """Paths from cave to end avoiding the small caves in seen (a frozenset).

    spare_visit (part 2) allows one step into a small cave that is already in seen.
    """
    if cave == "end":
        return 1
    total = 0
    for nxt in links[cave]:
        if nxt.isupper():
            total += paths(nxt, seen, spare_visit)
        elif nxt not in seen:
            total += paths(nxt, seen | {nxt}, spare_visit)
        elif spare_visit and nxt != "start":  # step 6
            total += paths(nxt, seen, False)
    return total


print("Part 1:", paths("start", frozenset({"start"})))  # step 4

# Part 2: now a single small cave may be visited twice (but not start or end).
#
# 5. Carry one more flag: is the second visit still unspent?
# 6. Stepping into a small cave already seen is then allowed once, if the
#    flag is set and the cave isn't start; it uses the flag up. (end can't
#    come up here: reaching end stops the path, so it is never in seen.)

print("Part 2:", paths("start", frozenset({"start"}), True))
