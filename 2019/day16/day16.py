# Part 1, the FFT done as the puzzle describes: in each phase, digit i of the output is the
# sum of every input digit times the pattern 0, 1, 0, -1 with each value repeated i + 1 times
# (skipping the very first value), keeping only the last digit.
#
# Part 2: the signal is repeated 10,000 times and the message starts at the offset given by
# its first seven digits, and that offset is past the middle of the signal. There the pattern
# for digit i is 0 for everything before i and 1 for everything from i to the end, so each
# new digit is just the sum of the digits from it to the end, mod 10.
# 1. Keep only the tail of the repeated signal from the offset on.
# 2. Each phase, sum it from the end backwards: new[i] = (old[i] + new[i + 1]) % 10.
# 3. After 100 phases the message is the first eight digits of the tail.

INPUT_FILE = "input.txt"
base_pattern = [0, 1, 0, -1]


def multiplier_sequence(offset):
    index2 = 0
    consumed = 0
    while True:
        yield base_pattern[index2]
        consumed += 1
        if consumed > offset:
            consumed = 0
            index2 += 1
            if index2 >= len(base_pattern):
                index2 = 0


def part1(signal, phases=100):
    current = signal
    for phase in range(0, phases):
        ans = ""
        for i in range(0, len(current)):
            seq = multiplier_sequence(i)
            next(seq)  # Throw away first element
            n = 0
            for index, d in enumerate(current):
                m = next(seq)
                n += int(d) * m
            r = abs(n) % 10
            ans += str(r)
        current = ans
    return current[:8]


def part2(signal, phases=100):
    offset = int(signal[:7])
    total = len(signal) * 10000
    assert offset * 2 >= total, "the shortcut needs the message in the second half"
    tail = [int(signal[i % len(signal)]) for i in range(offset, total)]  # step 1
    for _ in range(phases):  # step 2
        running = 0
        for i in range(len(tail) - 1, -1, -1):
            running = (running + tail[i]) % 10
            tail[i] = running
    return "".join(map(str, tail[:8]))  # step 3


def read(name):
    return open(name).read().strip()


if __name__ == '__main__':
    assert [part1(read(f)) for f in ("test.txt", "test2.txt", "test3.txt")] == ["24176176", "73745418", "52432133"]
    assert [part2(read(f)) for f in ("test4.txt", "test5.txt", "test6.txt")] == ["84462026", "78725270", "53553731"]
    signal = read(INPUT_FILE)
    print(f"Part 1: {part1(signal)}")
    print(f"Part 2: {part2(signal)}")
