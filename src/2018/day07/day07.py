import fileinput
import heapq
import re

import networkx as nx

steps = nx.DiGraph()
for line in fileinput.input("input.txt"):
    if m := re.match(r"Step (\w) must be finished before step (\w) can begin\.", line):
        steps.add_edge(m[1], m[2])

# Part 1: the order the steps are done in, picking the alphabetically first
# ready step each time.
#
# 1. networkx's lexicographical_topological_sort does exactly that.
#
# Part 2: with 5 workers and step X taking 60 + (X's place in the
# alphabet) seconds, how long does it take?
#
# 2. Simulate: whenever a worker is free, give it the alphabetically first
#    ready step; jump the clock to the next finish; a step is ready when
#    everything before it is finished.

print("Part 1:", "".join(nx.lexicographical_topological_sort(steps)))

WORKERS, BASE = 5, 60
waiting = {n: steps.in_degree(n) for n in steps}
ready = sorted(n for n, d in waiting.items() if d == 0)
busy, clock = [], 0  # heap of (finish time, step)
while ready or busy:
    while ready and len(busy) < WORKERS:  # step 2
        s = ready.pop(0)
        heapq.heappush(busy, (clock + BASE + ord(s) - 64, s))
    clock, done = heapq.heappop(busy)
    for nxt in steps.successors(done):
        waiting[nxt] -= 1
        if waiting[nxt] == 0:
            ready.append(nxt)
    ready.sort()
print("Part 2:", clock)
