import fileinput

banks = [line.strip() for line in fileinput.input(files="input.txt") if line.strip()]

# Part 1: in each bank, turn on two batteries (keeping their order) so the
# two digits make the largest number; add up those numbers.
#
# 1. A bigger first digit always wins: any 9x beats any 8y. So choose the
#    first digit to be as large as possible, then the second as large as
#    possible given the first.
# 2. The first digit cannot be the last battery, because a second one must
#    follow it. So take the largest digit in bank[:-1].
# 3. If that digit appears more than once, take its leftmost copy. That
#    leaves the most batteries to its right to choose the second digit from
#    (in 9891 the first 9 gives 99, the second 9 only 91).
# 4. The second digit is then the largest digit to the right of the first.
# 5. Brute force over all pairs would also do (100 digits, about 5000 pairs
#    a bank), but the greedy pick is one pass and extends to choosing more
#    than two batteries.


def max_joltage(bank, count):
    """Largest number from `count` digits of `bank`, kept in order."""
    digits = ""
    start = 0
    for left in range(count - 1, -1, -1):  # batteries still needed after this one
        window = bank[start:len(bank) - left]  # step 2: leave room for the rest
        best = max(window)  # step 1
        start += window.index(best) + 1  # step 3: leftmost copy; step 4: search after it
        digits += best
    return int(digits)


print("Part 1:", sum(max_joltage(bank, 2) for bank in banks))

# Part 2: the same, but turn on twelve batteries in each bank.
#
# 1. Brute force is now out: choosing 12 of 100 batteries is about 10**15
#    ways per bank.
# 2. The greedy argument from part 1 still holds digit by digit: every
#    answer has exactly 12 digits, so a larger first digit wins regardless
#    of the rest, then a larger second digit, and so on.
# 3. When picking a digit with `left` more still to come, it must leave at
#    least `left` batteries after it, so it is chosen from
#    bank[start : len(bank) - left]. Without that limit the greedy pick could
#    take a late 9 and run out of batteries before reaching twelve digits.
# 4. Take the leftmost copy of the largest digit in that window (part 1
#    step 3), and start the next window just after it. Taking an earlier
#    copy never shrinks what is left, so it is never worse.
# 5. Twelve windows of at most 100 digits: trivial work per bank.

print("Part 2:", sum(max_joltage(bank, 12) for bank in banks))
