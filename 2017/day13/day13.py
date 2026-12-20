import numpy as np

# Part 1: the severity of the trip leaving straight away: the sum of
# depth * range over the layers whose scanner catches the packet.
#
# 1. A scanner with range r sweeps down and back up, so it is at the top
#    every 2 * (r - 1) picoseconds. The packet reaches depth d at
#    picosecond delay + d, so the scanner there catches it when
#    (delay + d) % (2 * (r - 1)) == 0. No need to move any scanners.
#
# Part 2: the smallest delay that gets through without being caught at all.
#
# 2. Test delays a million at a time with numpy: start with every delay in
#    the chunk allowed and strike out the ones each layer catches.

CHUNK = 1 << 20


def read_layers(path):
    with open(path) as f:
        return [tuple(map(int, line.split(": "))) for line in f if line.strip()]


def caught(layers, delay=0):
    return [(d, r) for d, r in layers if (delay + d) % (2 * (r - 1)) == 0]  # step 1


def part1(layers):
    return sum(d * r for d, r in caught(layers))


def part2(layers):
    start = 0
    while True:  # step 2
        delays = np.arange(start, start + CHUNK)
        ok = np.ones(CHUNK, dtype=bool)
        for d, r in layers:
            ok &= (delays + d) % (2 * (r - 1)) != 0
        if ok.any():
            return int(delays[ok.argmax()])
        start += CHUNK


if __name__ == '__main__':
    example = read_layers("test.txt")
    assert (part1(example), part2(example)) == (24, 10)
    layers = read_layers("input.txt")
    print("Part 1:", part1(layers))
    print("Part 2:", part2(layers))
