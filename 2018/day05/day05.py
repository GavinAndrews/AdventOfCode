import fileinput
import string

# Part 1: how many units remain after all reactions?
#
# 1. Two adjacent units react (both vanish) if they are the same letter in
#    opposite cases. Use a stack: push each unit, unless it reacts with the
#    unit on top, in which case pop that instead. One pass finds the
#    fully-reacted result, because a reaction only ever exposes the two
#    units either side of it, which the stack then compares.
#
# Part 2: remove every unit of one letter (both cases) first; what is the
# shortest result? Try all 26.


def react(units):
    stack = []
    for u in units:
        if stack and stack[-1] != u and stack[-1].lower() == u.lower():
            stack.pop()
        else:
            stack.append(u)
    return stack


def part1(polymer):
    return len(react(polymer))


def part2(polymer):
    # removing a letter commutes with reacting, so start from the reacted polymer (much shorter)
    reacted = "".join(react(polymer))
    return min(len(react(u for u in reacted if u.lower() != letter)) for letter in string.ascii_lowercase)


if __name__ == '__main__':
    example = open("test.txt").read().strip()
    assert (part1(example), part2(example)) == (10, 4)
    polymer = "".join(fileinput.input("input.txt")).strip()
    print("Part 1:", part1(polymer))
    print("Part 2:", part2(polymer))
