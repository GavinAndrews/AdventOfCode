import fileinput
from functools import cache



def read_wires(name):
    wires = {}
    for line in fileinput.input(name):
        if line.strip():
            expr, target = line.strip().split(" -> ")
            wires[target] = expr.split()
    return wires

# Part 1: the signal on wire a.
#
# 1. Each line defines one wire as an expression of other wires or numbers:
#    "x", "NOT x", or "x OP y". Store the tokens by wire name.
# 2. Evaluate a wire by evaluating what it depends on first, recursively,
#    caching every wire's value (the circuit is a tree of shared parts, so
#    without the cache the work blows up).
# 3. Signals are 16-bit, so NOT and LSHIFT are masked with 0xFFFF.


def circuit(wires):
    """A cached signal(name) function for this circuit."""
    @cache
    def signal(name):
        if name.isdigit():
            return int(name)
        tokens = wires[name]
        if len(tokens) == 1:
            return signal(tokens[0])
        if tokens[0] == "NOT":
            return ~signal(tokens[1]) & 0xFFFF  # step 3
        a, op, b = tokens
        x, y = signal(a), signal(b)
        if op == "AND":
            return x & y
        if op == "OR":
            return x | y
        if op == "LSHIFT":
            return (x << y) & 0xFFFF
        return x >> y  # RSHIFT
    return signal


# Part 2: override wire b with part 1's signal on a, reset the others, and
# read a again.
#
# 4. Replace b's definition with that number and start a fresh cache.


def part2(wires):
    a = circuit(wires)("a")
    return circuit({**wires, "b": [str(a)]})("a")


if __name__ == '__main__':
    signal = circuit(read_wires("test.txt"))
    want = {"d": 72, "e": 507, "f": 492, "g": 114, "h": 65412, "i": 65079, "x": 123, "y": 456}
    assert all(signal(w) == v for w, v in want.items())
    wires = read_wires("input.txt")
    print("Part 1:", circuit(wires)("a"))
    print("Part 2:", part2(wires))
