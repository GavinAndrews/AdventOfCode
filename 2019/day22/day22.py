INPUT_FILE = 'input.txt'

# 1. Each technique moves the card at position p to a new position, and every
#    one of them is a linear map p -> a*p + b (mod n) for a deck of n cards:
#      deal into new stack:      p -> n - 1 - p        a = -1, b = -1
#      cut k:                    p -> p - k            a =  1, b = -k
#      deal with increment k:    p -> k * p            a =  k, b =  0
#    (A negative cut works by the same formula, because of the mod.)
#
# 2. Doing f(p) = a*p + b then g(p) = c*p + d gives g(f(p)) = (c*a)*p + (c*b + d),
#    another map of the same form. So the whole shuffle, however long, comes
#    down to one pair (a, b), worked out once.
#
# 3. Part 1: where does card 2019 end up in a deck of 10,007? Apply (a, b) to 2019.
#
# 4. Part 2: a deck of 119,315,717,514,047 cards shuffled 101,741,582,076,661
#    times, and the question is the other way round: which card ends at
#    position 2020?
#    - Repeating the shuffle m times is the map composed with itself m times.
#      Composing is associative, so it can be done by repeated squaring, as with
#      a power: about 47 squarings and 47 compositions, not 10^14 shuffles.
#    - Running backwards: if q = A*p + B, then p = (q - B) * A^-1 (mod n). n is
#      prime and A is not a multiple of it, so A has an inverse,
#      pow(A, -1, n) (Fermat's little theorem).


def read(fname):
    return [l.strip() for l in open(fname) if l.strip()]


def shuffle_map(lines, n):
    a, b = 1, 0  # the identity, p -> p
    for line in lines:
        if line == "deal into new stack":
            c, d = -1, -1
        elif line.startswith("cut"):
            c, d = 1, -int(line.split()[-1])
        else:
            c, d = int(line.split()[-1]), 0
        a, b = c * a % n, (c * b + d) % n  # step 2: then do this technique
    return a, b


def compose(f, g, n):  # f then g
    (a, b), (c, d) = f, g
    return c * a % n, (c * b + d) % n


def repeat(f, times, n):  # step 4: f done `times` times, by repeated squaring
    result, power = (1, 0), f
    while times:
        if times & 1:
            result = compose(result, power, n)
        power = compose(power, power, n)
        times >>= 1
    return result


def deck_after(lines, n):  # the deck, top first, for checking the examples
    a, b = shuffle_map(lines, n)
    deck = [None] * n
    for card in range(n):
        deck[(a * card + b) % n] = card
    return deck


if __name__ == '__main__':
    assert deck_after(read('test.txt'), 10) == [0, 3, 6, 9, 2, 5, 8, 1, 4, 7]
    assert deck_after(read('test2.txt'), 10) == [3, 0, 7, 4, 1, 8, 5, 2, 9, 6]
    assert deck_after(read('test3.txt'), 10) == [6, 3, 0, 7, 4, 1, 8, 5, 2, 9]
    assert deck_after(read('test4.txt'), 10) == [9, 2, 5, 8, 1, 4, 7, 0, 3, 6]
    assert repeat((3, 4), 5, 10007) == (3 ** 5 % 10007, 4 * (1 + 3 + 9 + 27 + 81) % 10007)

    lines = read(INPUT_FILE)

    n = 10007
    a, b = shuffle_map(lines, n)
    print(f"Part 1: {(a * 2019 + b) % n}")  # step 3

    n, times = 119315717514047, 101741582076661
    A, B = repeat(shuffle_map(lines, n), times, n)
    print(f"Part 2: {(2020 - B) * pow(A, -1, n) % n}")  # step 4: run backwards from position 2020
