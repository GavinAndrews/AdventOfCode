INPUT_FILE = 'input.txt'
#INPUT_FILE = 'test.txt'

# 1. Reading a packet.
#    A packet is a list of integers and lists. A small recursive-descent
#    reader turns the text into Python lists: on '[' read items until ']',
#    each item being a nested list or a run of digits. (eval would work too,
#    but would run whatever the file holds.)
#
# 2. Comparing two packets: order(a, b) is -1 if a comes first, 1 if b does,
#    and 0 if neither decides.
#    - two integers: the smaller comes first;
#    - two lists: compare item by item, and the first item that decides,
#      decides; if one list runs out first, the shorter list comes first;
#    - an integer against a list: wrap the integer as [n] and compare lists.
#
# 3. Part 1: add up the 1-based numbers of the pairs already in order.
#
# 4. Part 2: the positions of the dividers [[2]] and [[6]] once every packet
#    is sorted. No sort is needed: a divider's position is 1 plus the number
#    of packets that come before it, and [[6]] also comes after [[2]]. So
#    count, for each divider, the packets that order before it.


def parse(text):
    pos = 0

    def item():
        nonlocal pos
        if text[pos] == "[":
            pos += 1
            out = []
            while text[pos] != "]":
                out.append(item())
                if text[pos] == ",":
                    pos += 1
            pos += 1
            return out
        start = pos
        while text[pos].isdigit():
            pos += 1
        return int(text[start:pos])

    return item()


def order(a, b):
    if isinstance(a, int) and isinstance(b, int):
        return (a > b) - (a < b)
    if isinstance(a, int):
        a = [a]
    if isinstance(b, int):
        b = [b]
    for x, y in zip(a, b):
        r = order(x, y)
        if r:
            return r
    return (len(a) > len(b)) - (len(a) < len(b))


def read(fname):
    return [parse(l.strip()) for l in open(fname) if l.strip()]


def part1(packets):
    pairs = zip(packets[0::2], packets[1::2])
    return sum(i for i, (a, b) in enumerate(pairs, 1) if order(a, b) < 0)


def part2(packets):
    two, six = [[2]], [[6]]
    before_two = sum(1 for p in packets if order(p, two) < 0)
    before_six = sum(1 for p in packets if order(p, six) < 0)
    return (before_two + 1) * (before_six + 2)  # step 4: [[2]] itself also comes before [[6]]


if __name__ == '__main__':
    example = read('test.txt')
    assert part1(example) == 13 and part2(example) == 140

    packets = read(INPUT_FILE)
    print(f"Part 1: {part1(packets)}")
    print(f"Part 2: {part2(packets)}")
