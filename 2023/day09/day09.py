# Part 1: each line is a history of readings. Predict the next value of each
# and add them up.
#
# 1. Take the differences between neighbouring values, then the differences of
#    those, until a row is all zeros.
# 2. Working back up, each row's next value is its last value plus the next
#    value of the row below. That is the same as adding up the last value of
#    every row, so next(h) = h[-1] + next(differences(h)), with an all-zero
#    row predicting 0.
#
# Part 2: predict the value before the first instead.
#
# 3. Reversing a history turns "the value before the first" into "the next
#    value", so part 2 is part 1 on each history reversed.


def differences(h):
    return [b - a for a, b in zip(h, h[1:])]


def next_value(h):  # steps 1 and 2
    if not any(h):
        return 0
    return h[-1] + next_value(differences(h))


def read(path):
    return [[int(x) for x in line.split()] for line in open(path) if line.strip()]


def solve(path):
    histories = read(path)
    return sum(next_value(h) for h in histories), sum(next_value(h[::-1]) for h in histories)  # step 3


if __name__ == '__main__':
    assert solve("test.txt") == (114, 2)
    part1, part2 = solve("input.txt")
    print("Part 1:", part1)
    print("Part 2:", part2)
