# Part 1: the value after 2017 once 2017 insertions are done.
#
# 1. Simulate the circular buffer as a list: move forward `step` places,
#    insert the next value after the current position, and make it current.
#
# Part 2: the value after 0 once 50 million values have been inserted.
#
# 2. 0 never moves from index 0 (everything is inserted after something),
#    so only insertions at index 1 matter: track the position and the
#    buffer size, and remember the last value inserted at 1. No list needed.
# 3. Speed-up: when the position is far from the end, several insertions in
#    a row don't wrap round: each adds step + 1 to the position. Jump over
#    as many of those as fit in one go.

def read_step(path):
    with open(path) as f:
        return int(f.read())


def spin(step, last=2017):
    buffer, pos = [0], 0
    for value in range(1, last + 1):  # step 1
        pos = (pos + step) % len(buffer) + 1
        buffer.insert(pos, value)
    return buffer, pos


def part1(step):
    buffer, pos = spin(step)
    return buffer[(pos + 1) % len(buffer)]


def part2(step, total=50_000_000, trace=None):
    pos, size, after_zero = 0, 1, None
    while size <= total:
        pos = (pos + step) % size + 1  # insert value `size`, buffer grows to size + 1
        if pos == 1:
            after_zero = size
            if trace is not None:
                trace(size)
        size += 1
        # step 3: k more insertions without wrapping need pos + k*(step+1) + step < size + k
        k = max(0, (size - pos - step - 1) // step)
        k = min(k, total + 1 - size)
        pos += k * (step + 1)
        size += k
    return after_zero


if __name__ == '__main__':
    example = read_step("test.txt")
    assert part1(example) == 638
    buffer, _ = spin(example, 9)  # the puzzle's 9-insertion picture
    assert buffer == [0, 9, 5, 7, 2, 4, 3, 8, 6, 1] and part2(example, 9) == buffer[1]
    step = read_step("input.txt")
    print("Part 1:", part1(step))
    print("Part 2:", part2(step))
