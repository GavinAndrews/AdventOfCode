import fileinput
import heapq
import re

import networkx as nx

def read_steps(path):
    steps = nx.DiGraph()
    for line in fileinput.input(path):
        if m := re.match(r"Step (\w) must be finished before step (\w) can begin\.", line):
            steps.add_edge(m[1], m[2])
    return steps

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

def part1(steps):
    return "".join(nx.lexicographical_topological_sort(steps))


# returns the finishing time and every step's (step, start, finish)
def part2(steps, workers=5, base=60):
    waiting = {n: steps.in_degree(n) for n in steps}
    ready = sorted(n for n, d in waiting.items() if d == 0)
    busy, clock, log = [], 0, []  # heap of (finish time, step)
    while ready or busy:
        while ready and len(busy) < workers:  # step 2
            s = ready.pop(0)
            heapq.heappush(busy, (clock + base + ord(s) - 64, s))
            log.append((s, clock, clock + base + ord(s) - 64))
        clock, done = heapq.heappop(busy)
        for nxt in steps.successors(done):
            waiting[nxt] -= 1
            if waiting[nxt] == 0:
                ready.append(nxt)
        ready.sort()
    return clock, log


if __name__ == '__main__':
    example = read_steps("test.txt")
    assert part1(example) == "CABDFE" and part2(example, 2, 0)[0] == 15
    steps = read_steps("input.txt")
    print("Part 1:", part1(steps))
    print("Part 2:", part2(steps)[0])
