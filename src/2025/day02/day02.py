import fileinput

# The ranges are comma separated on one line (the example wraps them, so
# join all the lines first and ignore empty pieces from a trailing comma).
text = "".join(line.strip() for line in fileinput.input(files="input.txt"))
ranges = [tuple(map(int, r.split("-"))) for r in text.split(",") if r]

# Part 1: add up every ID in the ranges made of some digit sequence repeated
# twice (55, 6464, 123123).
#
# 1. Generate the invalid IDs rather than test every ID. If h is a k-digit
#    number, writing it twice puts one copy k places to the left:
#        hh = h * 10**k + h = h * (10**k + 1)
#    e.g. 123123 = 123 * 1001, 6464 = 64 * 101, 55 = 5 * 11.
# 2. h must have exactly k digits, 10**(k-1) <= h < 10**k, because the IDs
#    have no leading zeroes (0101 is not an ID). So each length k gives a
#    block of evenly spaced invalid IDs, a multiple m = 10**k + 1 apart.
# 3. For a range lo..hi, the h with lo <= h * m <= hi are
#    ceil(lo / m) <= h <= floor(hi / m). Clip that to the k-digit block from
#    step 2. Ceiling division is written -(-lo // m).
# 4. The IDs in the input have at most 10 digits, so k runs 1..5. Each k
#    gives an unbroken run of h, so its IDs add up to m * (sum of the h), an
#    arithmetic series, with no loop over the IDs at all.
# 5. A number has one digit count, so it can only be hh for one k: no ID is
#    counted twice.


def series(a, b):
    """Sum of the integers a..b (0 if the run is empty)."""
    return (a + b) * (b - a + 1) // 2 if a <= b else 0


total = 0
max_digits = max(len(str(hi)) for _, hi in ranges)
for lo, hi in ranges:
    for k in range(1, max_digits // 2 + 1):  # step 4
        m = 10**k + 1  # step 1
        first = max(10 ** (k - 1), -(-lo // m))  # steps 2 and 3
        last = min(10**k - 1, hi // m)
        total += m * series(first, last)  # step 4

print("Part 1:", total)

# Part 2: now an ID is invalid if it is some sequence repeated two OR MORE
# times (123123123, 1212121212, 1111111).
#
# 1. Generalise part 1 step 1. Work by the ID's length L and the block length
#    p, where p divides L and p < L. Writing a p-digit block h out L/p times
#    gives h * m with
#        m = 1 + 10**p + 10**(2p) + ... = (10**L - 1) // (10**p - 1)
#    e.g. L=6, p=2: m = 10101, and 12 * 10101 = 121212. Part 1 was the case
#    p = L/2, where m = 10**p + 1.
# 2. As before, h has exactly p digits, which also makes the ID exactly L
#    digits long; clip h to the range and sum the series. Call that S(L, p).
# 3. The trap: one ID can now be built in more than one way.
#    222222 = 2 (six times) = 22 (three times) = 222 (twice), and
#    1111111111 is a 1-block and a 5-block. Adding S(L, p) over every
#    divisor p counts these more than once (a set of generated IDs would
#    avoid that, but means listing them).
# 4. An ID that repeats with block p also repeats with any block q that p
#    divides and that divides L (two 12s side by side are a 1212 block). And
#    if it repeats with blocks p and q, it repeats with block gcd(p, q). So
#    the IDs built from block p, written A(p), satisfy
#        A(p) and A(q) overlap in exactly A(gcd(p, q)).
# 5. That is the setting for inclusion-exclusion over the prime factors of L.
#    Write a block length as p = L/d. Every invalid ID is in A(L/q) for some
#    prime q dividing L (choose the largest proper block). Including and
#    excluding over sets of distinct primes gives the Moebius function:
#        sum of invalid L-digit IDs = - sum over d | L, d > 1, of mu(d) * S(L, L/d)
#    where mu(d) is (-1)**(number of primes) when d is squarefree, else 0.
#    For L=6: +S(6,3) +S(6,2) -S(6,1). 222222 is in all three, so it is
#    counted 1 + 1 - 1 = once.
# 6. A given ID has one length L, so the lengths never overlap and their
#    totals simply add.


def mobius(n):
    result = 1
    q = 2
    while q * q <= n:
        if n % q == 0:
            n //= q
            if n % q == 0:  # repeated prime factor: not squarefree
                return 0
            result = -result
        q += 1
    return -result if n > 1 else result


def block_sum(lo, hi, length, p):
    """S(L, p): sum of L-digit IDs in lo..hi made of one p-digit block."""
    m = (10**length - 1) // (10**p - 1)  # step 1
    first = max(10 ** (p - 1), -(-lo // m))  # step 2
    last = min(10**p - 1, hi // m)
    return m * series(first, last)


total = 0
for lo, hi in ranges:
    for length in range(len(str(lo)), len(str(hi)) + 1):  # step 6
        for d in range(2, length + 1):
            if length % d == 0:
                total -= mobius(d) * block_sum(lo, hi, length, length // d)  # step 5

print("Part 2:", total)
