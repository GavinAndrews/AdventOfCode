import fileinput

HIGHEST = 4294967295

# Part 1: the lowest IP address not in any blocked range.
#
# 1. Sort the ranges by start and merge overlapping or touching ones (a
#    range starting at end + 1 joins on). The gaps between merged ranges
#    are exactly the allowed addresses.
#
# Part 2: how many addresses are allowed in all? Add up the gaps, including
# any before the first range and after the last, up to 4294967295.



def read_blocked(path):
    return sorted(tuple(map(int, line.split("-"))) for line in fileinput.input(path) if line.strip())


def merge(blocked):
    merged = []
    for lo, hi in blocked:  # step 1
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])
    return merged


def gaps(blocked, highest=HIGHEST):
    edges = [(-1, -1)] + merge(blocked) + [(highest + 1, highest + 1)]
    return [(a[1] + 1, b[0] - 1) for a, b in zip(edges, edges[1:]) if b[0] > a[1] + 1]


def solve(blocked, highest=HIGHEST):
    g = gaps(blocked, highest)
    return g[0][0], sum(hi - lo + 1 for lo, hi in g)


if __name__ == '__main__':
    assert solve(read_blocked("test.txt"), 9) == (3, 2)
    part1, part2 = solve(read_blocked("input.txt"))
    print("Part 1:", part1)
    print("Part 2:", part2)
