import fileinput
import string

polymer = "".join(fileinput.input("input.txt")).strip()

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


reacted = "".join(react(polymer))
print("Part 1:", len(reacted))
# removing a letter commutes with reacting, so start from the reacted polymer (much shorter)
print("Part 2:", min(len(react(u for u in reacted if u.lower() != letter)) for letter in string.ascii_lowercase))
