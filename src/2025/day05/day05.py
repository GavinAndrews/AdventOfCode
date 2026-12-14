import fileinput
from bisect import bisect_right

lines = [line.strip() for line in fileinput.input(files="input.txt")]
blank = lines.index("")
ranges = [tuple(map(int, line.split("-"))) for line in lines[:blank]]
ids = [int(line) for line in lines[blank + 1:] if line]

# Part 1: count the available IDs that fall inside at least one fresh range
# (ranges are inclusive and may overlap).
#
# 1. Checking every ID against every range would do here (about 1000 IDs by
#    190 ranges), but merging the ranges first makes the check cheap and
#    gives a clean picture of what "fresh" covers.
# 2. Merge: sort the ranges by start and sweep left to right. If a range
#    starts at or before the end of the current merged range, it overlaps
#    it, so extend the end (taking the max: a range can sit entirely inside
#    another). Otherwise it starts a new merged range.
# 3. Merged ranges are disjoint and sorted, so for an ID x only one range can
#    hold it: the last one whose start is <= x. bisect_right on the starts
#    finds it in O(log n). x is fresh if it is also <= that range's end.
# 4. Merging also joins ranges that only touch (3-5 and 6-8 become 3-8),
#    which does not change which IDs are inside.


def merge(ranges):
    merged = []
    for lo, hi in sorted(ranges):  # step 2
        if merged and lo <= merged[-1][1] + 1:  # overlaps or touches (step 4)
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])
    return merged


merged = merge(ranges)
starts = [lo for lo, _ in merged]


def is_fresh(x):
    i = bisect_right(starts, x) - 1  # step 3: last range starting at or before x
    return i >= 0 and x <= merged[i][1]


print("Part 1:", sum(is_fresh(x) for x in ids))

# Part 2: how many distinct IDs do the fresh ranges cover altogether?
#
# 1. The ranges run up to about 5 * 10**14, so listing the IDs in a set is
#    out of the question.
# 2. Adding up the lengths of the raw ranges would count overlaps twice
#    (12-18 and 16-20 share 16, 17, 18).
# 3. The merged ranges from part 1 are disjoint, so every covered ID is in
#    exactly one of them; their lengths can simply be added. Each range
#    is inclusive, so lo..hi holds hi - lo + 1 IDs.

print("Part 2:", sum(hi - lo + 1 for lo, hi in merged))  # step 3
