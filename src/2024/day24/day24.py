import fileinput
import random

start_block, gate_block = "".join(fileinput.input("input.txt")).strip().split("\n\n")
start = {name: int(v) for name, v in (line.split(": ") for line in start_block.splitlines())}
gates = {}
for line in gate_block.splitlines():
    a, op, b, _, out = line.split()
    gates[out] = (op, a, b)

# Part 1: the decimal number on the z wires once every gate has its value.
#
# 1. Each wire is either given or the output of one AND/OR/XOR gate:
#    evaluate recursively. z00 is the lowest bit.
#
# Part 2: the circuit is meant to add the x number and the y number, but
# four pairs of gate outputs have been swapped. Name the 8 wires.
#
# 2. A correct adder is a ripple-carry adder, and in one every gate fits a
#    pattern (bit 0 is a half adder, the last z is the final carry):
#      - a z output comes from an XOR (except the last z, from an OR);
#      - an XOR that doesn't read x and y directly must output a z;
#      - an XOR that reads x and y (bit > 0) must feed another XOR;
#      - an AND (bit > 0) must feed an OR.
#    The outputs of gates breaking those rules are the swapped wires.
# 3. Check the answer: the rules name the wires but not which pairs were
#    swapped, so try every way of pairing the 8 wires (105 ways) and
#    confirm that one of them makes the circuit add 50 random pairs of
#    numbers correctly.


def number(prefix, value):
    return sum(value(w) << int(w[1:]) for w in sorted(set(gates) | set(start)) if w.startswith(prefix))


def evaluator(inputs, gates):
    memo = dict(inputs)

    def value(w, depth=0):
        if w not in memo:
            if depth > 300:  # a swap can make a loop
                raise RecursionError
            op, a, b = gates[w]
            x, y = value(a, depth + 1), value(b, depth + 1)
            memo[w] = x & y if op == "AND" else x | y if op == "OR" else x ^ y
        return memo[w]
    return value


print("Part 1:", number("z", evaluator(start, gates)))

last_z = max(w for w in gates if w.startswith("z"))
feeds = {w: {g[0] for g in gates.values() if w in g[1:]} for w in gates}
is_xy = lambda a: a[0] in "xy"
bad = set()
for out, (op, a, b) in gates.items():  # step 2
    first_bit = {a, b} == {"x00", "y00"}
    if out.startswith("z") and out != last_z and op != "XOR":
        bad.add(out)
    if op == "XOR" and not is_xy(a) and not out.startswith("z"):
        bad.add(out)
    if op == "XOR" and is_xy(a) and not first_bit and "XOR" not in feeds[out]:
        bad.add(out)
    if op == "AND" and not first_bit and "OR" not in feeds[out]:
        bad.add(out)
assert len(bad) == 8


def pairings(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for i, other in enumerate(rest):
        for more in pairings(rest[:i] + rest[i + 1:]):
            yield [(first, other)] + more


bits = sum(w.startswith("x") for w in start)
random.seed(24)
tests = [(random.getrandbits(bits), random.getrandbits(bits)) for _ in range(50)]


def adds(fixed):
    for x, y in tests:
        inputs = {f"x{i:02d}": x >> i & 1 for i in range(bits)} | {f"y{i:02d}": y >> i & 1 for i in range(bits)}
        try:
            if number("z", evaluator(inputs, fixed)) != x + y:
                return False
        except RecursionError:
            return False
    return True


def swapped(pairs):
    fixed = dict(gates)
    for a, b in pairs:
        fixed[a], fixed[b] = gates[b], gates[a]
    return fixed


assert any(adds(swapped(p)) for p in pairings(sorted(bad)))  # step 3
print("Part 2:", ",".join(sorted(bad)))
