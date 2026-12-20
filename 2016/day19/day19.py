from collections import deque

# Part 1: elves in a circle each steal from the elf on their left; which elf
# ends up with all the presents?
#
# 1. This is the Josephus problem with every second elf removed. Writing
#    n = 2^m + l (l < 2^m), the winner is 2l + 1.
#
# Part 2: now each elf steals from the elf directly across the circle.
#
# 2. Simulate it with two queues holding the two halves of the circle: the
#    elf across from the stealer is always at the front of the second half.
#    Remove that elf, move the stealer to the back, and rebalance the
#    halves. Each turn is O(1), so 3 million elves take a few seconds.
# 3. Both are checked against a slow direct simulation for small circles.


def josephus(n):  # step 1
    return 2 * (n - (1 << (n.bit_length() - 1))) + 1


def across(n):  # step 2
    left = deque(range(1, n // 2 + 1))
    right = deque(range(n // 2 + 1, n + 1))
    while left and right:
        if len(left) > len(right):
            left.pop()
        else:
            right.popleft()
        right.append(left.popleft())
        left.append(right.popleft())
    return (left or right)[0]


def read_elves(path):
    with open(path) as f:
        return int(f.read())


def slow(n, rule, trace=None):  # step 3
    """trace(stealer, victim) sees each theft, as elf numbers."""
    circle, i = list(range(1, n + 1)), 0
    while len(circle) > 1:
        victim = (i + 1) % len(circle) if rule == "left" else (i + len(circle) // 2) % len(circle)
        if trace is not None:
            trace(circle[i], circle[victim])
        circle.pop(victim)
        if victim > i:
            i += 1
        i %= len(circle)
    return circle[0]


if __name__ == '__main__':
    assert all(josephus(n) == slow(n, "left") and across(n) == slow(n, "across") for n in range(1, 200))
    assert (josephus(read_elves("test.txt")), across(read_elves("test.txt"))) == (3, 2)
    elves = read_elves("input.txt")
    print("Part 1:", josephus(elves))
    print("Part 2:", across(elves))
