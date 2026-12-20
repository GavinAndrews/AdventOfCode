import fileinput

blocks = "".join(fileinput.input("input.txt")).strip().split("\n\n")
seeds = list(map(int, blocks[0].split(":")[1].split()))
maps = [[tuple(map(int, line.split())) for line in block.splitlines()[1:]] for block in blocks[1:]]

# Part 1: the lowest location number for any of the seeds.
#
# 1. Each map is a list of (destination start, source start, length) lines:
#    a number in [source, source + length) moves to the same offset from
#    destination; any other number stays as it is. The maps run in order
#    seed -> soil -> ... -> location.
#
# Part 2: the seed numbers are really pairs (start, length) of ranges:
# billions of seeds.
#
# 2. Push whole ranges through instead of single numbers. A map line cuts a
#    range into the part it covers (moved by destination - source) and up
#    to two leftover pieces, which go on to the map's other lines; whatever
#    no line covers passes through unchanged.
# 3. The answer is the smallest start among the final location ranges.


def map_ranges(ranges, lines):  # step 2: ranges are (start, end) with end exclusive
    out = []
    for dest, src, length in lines:
        left = []
        for a, b in ranges:
            lo, hi = max(a, src), min(b, src + length)
            if lo < hi:
                out.append((lo - src + dest, hi - src + dest))
                if a < lo:
                    left.append((a, lo))
                if hi < b:
                    left.append((hi, b))
            else:
                left.append((a, b))
        ranges = left
    return out + ranges


def lowest(ranges):
    for lines in maps:
        ranges = map_ranges(ranges, lines)
    return min(a for a, _ in ranges)  # step 3


print("Part 1:", lowest([(s, s + 1) for s in seeds]))  # a single seed is a range of length 1
print("Part 2:", lowest([(s, s + n) for s, n in zip(seeds[::2], seeds[1::2])]))
