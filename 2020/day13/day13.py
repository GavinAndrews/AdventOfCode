INPUT_FILE = 'input.txt'
#INPUT_FILE = 'test.txt'

# Part 1: bus b leaves at every multiple of b, so after arriving at time T it
#    next leaves at the first multiple of b not before T, after a wait of
#    (-T) mod b. Take the bus with the shortest wait; answer bus * wait.
#
# Part 2: find the earliest t where the bus at position i in the list leaves
#    at t + i, for every bus (x is no constraint). That is a set of remainders,
#        t = -i (mod b)   for each bus b at position i,
#    the Chinese remainder theorem. The bus IDs are all prime, so a solution
#    exists and repeats every product of the IDs.
# 1. Build the answer one bus at a time. Suppose t = r (mod M) suits every bus
#    so far, where M is the product of their IDs. Every time that suits them
#    is r + M*k for some whole k.
# 2. For the next bus b at position i we need r + M*k = -i (mod b), so
#        k = (-i - r) * M^-1 (mod b).
#    M is a product of other primes, so it has an inverse mod b,
#    pow(M, -1, b). That gives k directly, with no search.
# 3. The new r is r + M*k (now below M*b), and M becomes M*b. After the
#    last bus, r is the earliest t, since every solution is r plus a multiple
#    of the product.


def read(fname):
    lines = [l.strip() for l in open(fname) if l.strip()]
    arrive = int(lines[0])
    buses = [(i, int(b)) for i, b in enumerate(lines[1].split(",")) if b != "x"]
    return arrive, buses


def part1(arrive, buses):
    wait, bus = min((-arrive % b, b) for _, b in buses)
    return bus * wait


def part2(buses):
    r, m = 0, 1
    for i, b in buses:
        k = (-i - r) * pow(m, -1, b) % b  # step 2
        r, m = r + m * k, m * b  # step 3
    return r


if __name__ == '__main__':
    assert part1(*read('test.txt')) == 295
    assert part2(read('test.txt')[1]) == 1068781
    assert part2(read('test2.txt')[1]) == 779210
    for text, t in [("17,x,13,19", 3417), ("67,7,59,61", 754018), ("67,7,x,59,61", 1261476), ("1789,37,47,1889", 1202161486)]:
        assert part2([(i, int(b)) for i, b in enumerate(text.split(",")) if b != "x"]) == t

    arrive, buses = read(INPUT_FILE)
    print(f"Part 1: {part1(arrive, buses)}")
    print(f"Part 2: {part2(buses)}")
