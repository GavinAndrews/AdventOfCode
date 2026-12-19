import fileinput
from math import prod

hex_text = "".join(fileinput.input("input.txt")).strip()

# Part 1: decode the transmission into its nested packets and add up every
# packet's version number.
#
# 1. Turn the hex into bits: each hex digit is exactly 4 bits, so
#    format(int(digit, 16), "04b") per digit keeps the leading zeros that a
#    single int(hex_text, 16) would lose.
# 2. Every packet starts with a 3-bit version and a 3-bit type ID.
#    - Type 4 is a literal: 5-bit groups follow, each a "more?" flag bit and
#      4 bits of the number; the group with flag 0 is the last.
#    - Any other type is an operator. One bit says how its sub-packets are
#      delimited: 0 then a 15-bit total length in bits, or 1 then an 11-bit
#      count of sub-packets.
# 3. That is a recursive grammar, so parse it by recursive descent: a
#    function reads one packet starting at a bit position and returns the
#    packet and the position just after it. An operator calls it again for
#    each sub-packet, either until it has used up the given number of bits
#    or until it has read the given number of packets.
# 4. The packet becomes a small tree (version, type, value or children).
#    Part 1 walks the tree summing versions; part 2 will evaluate it.
# 5. The 0 bits padding the end of the hex are never reached: parsing stops
#    once the outermost packet is complete.


def to_bits(hex_text):
    return "".join(format(int(d, 16), "04b") for d in hex_text)  # step 1


def parse(bits, i=0):
    """Read the packet starting at bit i: (packet, position after it).
    A packet is a dict with version, type and either value or children."""
    version, type_id = int(bits[i:i + 3], 2), int(bits[i + 3:i + 6], 2)  # step 2
    i += 6
    if type_id == 4:
        value, more = 0, True
        while more:
            more = bits[i] == "1"
            value = value << 4 | int(bits[i + 1:i + 5], 2)
            i += 5
        return {"version": version, "type": type_id, "value": value}, i
    children = []
    if bits[i] == "0":
        length, i = int(bits[i + 1:i + 16], 2), i + 16
        end = i + length
        while i < end:  # step 3: until the bits are used up
            child, i = parse(bits, i)
            children.append(child)
    else:
        count, i = int(bits[i + 1:i + 12], 2), i + 12
        for _ in range(count):  # step 3: until enough packets are read
            child, i = parse(bits, i)
            children.append(child)
    return {"version": version, "type": type_id, "children": children}, i


def version_sum(packet):
    return packet["version"] + sum(version_sum(c) for c in packet.get("children", []))  # step 4


packet, _ = parse(to_bits(hex_text))
print("Part 1:", version_sum(packet))

# Part 2: evaluate the expression the packets spell out. Type 4 is a
# number; the others are operators on their sub-packets' values:
#     0 sum, 1 product, 2 minimum, 3 maximum,
#     5 greater than, 6 less than, 7 equal to (1 if true, else 0).
#
# 6. Evaluate the tree bottom up: a packet's value is its operator applied to
#    its children's values, so evaluate the children first (recursion again).
# 7. Sum, product, min and max take any number of values, and with a single
#    sub-packet each gives that value back, as the puzzle says. The three
#    comparisons always have exactly two sub-packets; int(True) is 1 and
#    int(False) is 0, which is exactly the 1-or-0 the puzzle wants.
# 8. Python's integers have no size limit, so big products are exact.

OPERATORS = {
    0: sum,
    1: prod,
    2: min,
    3: max,
    5: lambda v: int(v[0] > v[1]),
    6: lambda v: int(v[0] < v[1]),
    7: lambda v: int(v[0] == v[1]),
}


def evaluate(packet):
    if packet["type"] == 4:
        return packet["value"]
    return OPERATORS[packet["type"]]([evaluate(c) for c in packet["children"]])  # steps 6, 7


print("Part 2:", evaluate(packet))
