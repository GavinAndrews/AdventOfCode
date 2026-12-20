import math
import re

INPUT_FILE = 'input.txt'
#INPUT_FILE = 'test.txt'

# Each blueprint gives the cost of four robots (ore, clay, obsidian, geode).
# One robot of each kind mines one of its material a minute, the factory
# builds one robot a minute, and the question is the most geodes in T minutes.
# Searching minute by minute (wait, or build one of four) is far too big, so:
#
# 1. Branch on which robot to build next, not on what to do each minute: wait,
#    collecting, until it is affordable, then build it. That skips all the
#    pointless waiting choices. A robot needs something to pay for it being
#    mined already (no obsidian robot without a clay robot), or it is never
#    affordable.
# 2. Never build more robots of a kind than any recipe can spend in one
#    minute (the factory makes only one robot a minute, so more could never
#    be used). Stop building it once the stock already covers every minute
#    left as well. Geode robots have no limit.
# 3. A geode robot built at minute t cracks T - t geodes by the end, so count
#    them all when it is built. That makes a bound easy: even building a geode
#    robot in every remaining minute adds at most left * (left - 1) / 2. If
#    that cannot beat the best found so far, drop the branch. Trying the geode
#    robot first finds a good answer early, so the bound bites sooner.
# 4. Part 1 adds id * best over every blueprint in 24 minutes; part 2
#    multiplies the best of the first three in 32 minutes.


def read(fname):
    bps = []
    for line in open(fname):
        n = list(map(int, re.findall(r"\d+", line)))
        if n:
            # costs[k] = (ore, clay, obsidian) for robot k: 0 ore, 1 clay, 2 obsidian, 3 geode
            bps.append((n[0], [(n[1], 0, 0), (n[2], 0, 0), (n[3], n[4], 0), (n[5], 0, n[6])]))
    return bps


def best(costs, T):
    """The most geodes in T minutes, and a plan that gets them: [minute built, robot]."""
    cap = [max(c[0] for c in costs), costs[2][1], costs[3][2]]  # step 2
    found = [0, []]

    def dfs(t, robots, stock, geodes, plan):
        left = T - t
        if geodes > found[0]:
            found[0], found[1] = geodes, list(plan)
        if geodes + left * (left - 1) // 2 <= found[0]:  # step 3
            return
        for k in (3, 2, 1, 0):
            if k < 3 and (robots[k] >= cap[k] or stock[k] >= cap[k] * left):  # step 2
                continue
            need = costs[k]
            wait = 0
            for m in range(3):
                if need[m] > stock[m]:
                    if robots[m] == 0:
                        break  # step 1: nothing mines this yet
                    wait = max(wait, -(-(need[m] - stock[m]) // robots[m]))
            else:
                dt = wait + 1  # step 1: collect for `wait` minutes, then a minute to build
                if t + dt >= T:
                    continue
                new_stock = [stock[m] + robots[m] * dt - need[m] for m in range(3)]
                new_robots = list(robots)
                if k < 3:
                    new_robots[k] += 1
                plan.append([t + dt, k])
                dfs(t + dt, new_robots, new_stock, geodes + (T - t - dt if k == 3 else 0), plan)
                plan.pop()

    dfs(0, [1, 0, 0], [0, 0, 0], 0, [])
    return found[0], found[1]


def part1(bps):
    return sum(i * best(costs, 24)[0] for i, costs in bps)


def part2(bps):
    return math.prod(best(costs, 32)[0] for _, costs in bps[:3])


if __name__ == '__main__':
    example = read('test.txt')
    assert [best(c, 24)[0] for _, c in example] == [9, 12]
    assert [best(c, 32)[0] for _, c in example] == [56, 62]

    bps = read(INPUT_FILE)
    print(f"Part 1: {part1(bps)}")
    print(f"Part 2: {part2(bps)}")
