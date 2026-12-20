import fileinput

step = int(next(line for line in fileinput.input("input.txt") if line.strip()))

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

buffer, pos = [0], 0
for value in range(1, 2018):  # step 1
    pos = (pos + step) % len(buffer) + 1
    buffer.insert(pos, value)
print("Part 1:", buffer[(pos + 1) % len(buffer)])

TOTAL = 50_000_000
pos, size, after_zero = 0, 1, None
while size <= TOTAL:
    pos = (pos + step) % size + 1  # insert value `size`, buffer grows to size + 1
    if pos == 1:
        after_zero = size
    size += 1
    # step 3: k more insertions without wrapping need pos + k*(step+1) + step < size + k
    k = max(0, (size - pos - step - 1) // step)
    k = min(k, TOTAL + 1 - size)
    pos += k * (step + 1)
    size += k
print("Part 2:", after_zero)
