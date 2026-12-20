import fileinput

parts = [tuple(map(int, line.strip().split("/"))) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the strength of the strongest bridge.
#
# 1. A bridge starts from a 0 port; each component joins on by a port
#    matching the free end, and its other port becomes the new free end.
#    Each component can be used once. Strength is the sum of all ports.
# 2. Depth-first search over every bridge, tracking (length, strength).
#    With ~55 components this is quick.
#
# Part 2: the strength of the longest bridge (strongest among the longest).
#
# 3. Collect (length, strength) for every bridge; part 1 takes the best
#    strength, part 2 the best (length, strength) pair.


def bridges(end, used, length, strength):
    yield length, strength
    for i, (a, b) in enumerate(parts):
        if i not in used and end in (a, b):
            yield from bridges(b if a == end else a, used | {i}, length + 1, strength + a + b)


found = list(bridges(0, frozenset(), 0, 0))
print("Part 1:", max(s for _, s in found))
print("Part 2:", max(found)[1])  # step 3
