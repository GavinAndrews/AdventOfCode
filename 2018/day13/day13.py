import fileinput

# Part 1: carts run round a track of straights, curves (/ and \) and
# intersections (+). Where is the first crash?
#
# 1. Hold each cart's position and heading as complex numbers, x + y*1j with
#    y growing downwards. Turning left is then multiplying the heading by -1j
#    and turning right by 1j.
# 2. A curve swaps the heading's parts: "/" sends (dx, dy) to (-dy, -dx) and
#    "\" sends it to (dy, dx).
# 3. At an intersection a cart turns left, goes straight, then turns right,
#    in that order round and round, so each cart keeps a count of the
#    intersections it has crossed.
# 4. Each tick moves the carts one at a time in reading order (top row first,
#    left to right). A cart that moves onto another crashes, and both leave
#    the track at once, so a cart that has crashed earlier in the tick does
#    not move.
#
# Part 2: keep running, removing crashed carts, until one cart is left.
# Where is it at the end of that tick?

HEADINGS = {"^": -1j, "v": 1j, "<": -1, ">": 1}
TURNS = (-1j, 1, 1j)  # step 3: left, straight, right


def read_track(lines):
    track, carts = {}, []
    for y, line in enumerate(lines):
        for x, c in enumerate(line.rstrip("\n")):
            if c in HEADINGS:
                carts.append([complex(x, y), HEADINGS[c], 0])
                c = "|" if c in "^v" else "-"
            if c != " ":
                track[complex(x, y)] = c
    return track, carts


def snapshot(carts):
    return [[int(p.real), int(p.imag), int(h.real), int(h.imag)] for p, h, _ in carts]


# run returns the first crash and where the last cart ends up (None if no cart
# is left); if trace is a list, each tick's carts [x, y, dx, dy] and crash
# sites are appended to it
def run(lines, trace=None):
    track, carts = read_track(lines)
    first = None
    while len(carts) > 1:
        carts.sort(key=lambda cart: (cart[0].imag, cart[0].real))  # step 4
        if trace is not None:
            trace.append({"carts": snapshot(carts), "crashes": []})
        crashed = set()
        for i, cart in enumerate(carts):
            if i in crashed:
                continue
            pos, head, crossings = cart
            pos += head
            piece = track[pos]
            if piece == "/":  # step 2
                head = complex(-head.imag, -head.real)
            elif piece == "\\":
                head = complex(head.imag, head.real)
            elif piece == "+":  # step 3
                head *= TURNS[crossings % 3]
                crossings += 1
            cart[:] = [pos, head, crossings]
            hit = [j for j, other in enumerate(carts) if j != i and j not in crashed and other[0] == pos]
            if hit:
                crashed |= {i, *hit}
                first = first or (int(pos.real), int(pos.imag))
                if trace is not None:
                    trace[-1]["crashes"].append([int(pos.real), int(pos.imag)])
        carts = [cart for i, cart in enumerate(carts) if i not in crashed]
    if trace is not None:
        trace.append({"carts": snapshot(carts), "crashes": []})
    last = (int(carts[0][0].real), int(carts[0][0].imag)) if carts else None
    return first, last


if __name__ == '__main__':
    assert run(open("test.txt"))[0] == (7, 3)
    assert run(open("test2.txt"))[1] == (6, 4)
    part1, part2 = run(fileinput.input(files="input.txt"))
    print("Part 1: %d,%d" % part1)
    print("Part 2: %d,%d" % part2)
