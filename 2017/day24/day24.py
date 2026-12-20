import fileinput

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
# 3. Collect (length, strength, path) for every bridge; part 1 takes the
#    best strength, part 2 the best (length, strength) pair. The path, a
#    linked pair (last component, rest of the path), is kept for the
#    visualisation; unwind() turns it into a list.


def read_parts(path):
    return [tuple(map(int, line.strip().split("/"))) for line in fileinput.input(path) if line.strip()]


def bridges(parts, end=0, used=frozenset(), length=0, strength=0, path=None):
    yield length, strength, path
    for i, (a, b) in enumerate(parts):
        if i not in used and end in (a, b):  # step 1
            yield from bridges(parts, b if a == end else a, used | {i}, length + 1, strength + a + b, (i, path))


def unwind(path):
    """The components of a bridge in order, from its (last, (previous, ...)) path."""
    out = []
    while path:
        i, path = path
        out.append(i)
    return out[::-1]


def solve(parts):
    found = list(bridges(parts))  # step 2
    return max(s for _, s, _ in found), max(found, key=lambda f: f[:2])[1]  # step 3


if __name__ == '__main__':
    assert solve(read_parts("test.txt")) == (31, 19)
    part1, part2 = solve(read_parts("input.txt"))
    print("Part 1:", part1)
    print("Part 2:", part2)
