import fileinput
from collections import Counter

stones = Counter(map(int, "".join(fileinput.input("input.txt")).split()))

# Part 1: how many stones after blinking 25 times?
#
# 1. Each blink, every stone changes by the first rule that applies: 0
#    becomes 1; a number with an even count of digits splits into its left
#    and right halves; anything else is multiplied by 2024.
# 2. The order of the stones never matters and the same numbers come up
#    again and again, so keep a count per number instead of a list.
#
# Part 2: after 75 blinks (hundreds of trillions of stones, but only a few
# thousand different numbers).


def change(n):  # step 1
    if n == 0:
        return [1]
    s = str(n)
    if len(s) % 2 == 0:
        return [int(s[:len(s) // 2]), int(s[len(s) // 2:])]
    return [n * 2024]


def blink(stones, times):  # step 2
    for _ in range(times):
        nxt = Counter()
        for n, count in stones.items():
            for m in change(n):
                nxt[m] += count
        stones = nxt
    return stones.total()


print("Part 1:", blink(stones, 25))
print("Part 2:", blink(stones, 75))
