import fileinput

blocked = sorted(tuple(map(int, line.split("-"))) for line in fileinput.input("input.txt") if line.strip())
HIGHEST = 4294967295

# Part 1: the lowest IP address not in any blocked range.
#
# 1. Sort the ranges by start and merge overlapping or touching ones (a
#    range starting at end + 1 joins on). The gaps between merged ranges
#    are exactly the allowed addresses.
#
# Part 2: how many addresses are allowed in all? Add up the gaps, including
# any before the first range and after the last, up to 4294967295.

merged = []
for lo, hi in blocked:  # step 1
    if merged and lo <= merged[-1][1] + 1:
        merged[-1][1] = max(merged[-1][1], hi)
    else:
        merged.append([lo, hi])

edges = [(-1, -1)] + merged + [(HIGHEST + 1, HIGHEST + 1)]
gaps = [(a[1] + 1, b[0] - 1) for a, b in zip(edges, edges[1:]) if b[0] > a[1] + 1]
print("Part 1:", gaps[0][0])
print("Part 2:", sum(hi - lo + 1 for lo, hi in gaps))
