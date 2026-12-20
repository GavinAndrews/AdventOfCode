import re
from collections import deque

INPUT_FILE = 'input.txt'
#INPUT_FILE = 'test.txt'

# 1. The tunnels are a graph of ~60 valves, but only ~15 have any flow; the
#    rest are just corridors. A breadth-first search from AA and from each
#    valve with flow gives the minutes between every pair of valves that
#    matter, so the walk becomes "go to a useful valve, open it, repeat".
#
# 2. A valve opened with t minutes left releases flow * t in all. Walk every
#    order of useful valves that fits in the time with a depth-first search,
#    from AA. Each step goes to an unopened valve, at a cost of the distance
#    plus 1 minute to open it, and stops when nothing more is in reach. The
#    deadline cuts the walk short: there are a few tens of thousands of
#    routes, not 15!.
#
# 3. Record, for every set of opened valves (a bitmask), the best pressure any
#    route opening exactly that set achieves, and that route. A route's
#    pressure is known as soon as each valve opens, so every partial route
#    counts too: you can stop and wait at any point.
#
# Part 1: 30 minutes alone, so the best value in the table.
#
# 4. Part 2: 26 minutes, with an elephant working alongside. The two never open
#    the same valve, so the answer is the best pair of disjoint sets,
#        best[A] + best[B]   with   A & B == 0,
#    from one table for 26 minutes. Sort the sets by pressure, best first. For
#    each A, only a B scoring at least (best so far - best[A]) can help, so
#    break out of the inner loop as soon as the scores fall below that.


def read(fname):
    flow, tunnels = {}, {}
    for v, f, us in re.findall(r"Valve (\w+) has flow rate=(\d+); tunnels? leads? to valves? (.*)", open(fname).read()):
        flow[v], tunnels[v] = int(f), us.split(", ")
    return flow, tunnels


def distances(flow, tunnels):  # step 1
    useful = [v for v in sorted(flow) if flow[v]]
    dist = {}
    for start in ["AA"] + useful:
        seen, queue = {start: 0}, deque([start])
        while queue:
            u = queue.popleft()
            for w in tunnels[u]:
                if w not in seen:
                    seen[w] = seen[u] + 1
                    queue.append(w)
        dist[start] = {v: seen[v] for v in useful}
    return useful, dist


def routes(flow, tunnels, minutes):
    """Best pressure, and its plan [(valve, minute opened)], for each set of valves."""
    useful, dist = distances(flow, tunnels)
    bit = {v: 1 << i for i, v in enumerate(useful)}
    best = {}

    def walk(at, left, mask, pressure, plan):  # step 2
        if pressure > best.get(mask, (-1,))[0]:
            best[mask] = (pressure, plan)  # step 3
        for v in useful:
            t = left - dist[at][v] - 1
            if t > 0 and not mask & bit[v]:
                walk(v, t, mask | bit[v], pressure + flow[v] * t, plan + [(v, minutes - t)])

    walk("AA", minutes, 0, 0, [])
    return best


def part1(flow, tunnels):
    pressure, plan = max(routes(flow, tunnels, 30).values())
    return pressure, [plan]


def part2(flow, tunnels):
    ranked = sorted(routes(flow, tunnels, 26).items(), key=lambda kv: -kv[1][0])
    top, plans = 0, None
    for i, (a, (pa, plan_a)) in enumerate(ranked):
        if 2 * pa < top:
            break  # even pairing A with itself could not beat the best
        for b, (pb, plan_b) in ranked[i:]:
            if pa + pb <= top:
                break  # step 4: the rest of the list scores lower still
            if not a & b:
                top, plans = pa + pb, [plan_a, plan_b]
    return top, plans


if __name__ == '__main__':
    example = read('test.txt')
    assert part1(*example)[0] == 1651 and part2(*example)[0] == 1707

    flow, tunnels = read(INPUT_FILE)
    print(f"Part 1: {part1(flow, tunnels)[0]}")
    print(f"Part 2: {part2(flow, tunnels)[0]}")
