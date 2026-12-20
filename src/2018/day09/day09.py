import fileinput
import re
from collections import deque

players, last = map(int, re.findall(r"\d+", "".join(fileinput.input("input.txt"))))

# Part 1: the winning score.
#
# 1. Keep the circle in a deque with the current marble at the right end;
#    rotating it moves "current" cheaply.
# 2. A normal marble goes between the marbles 1 and 2 clockwise of the
#    current one: rotate left by 1 and append. A multiple of 23 is kept:
#    the player also takes the marble 7 counter-clockwise (rotate right by
#    7 and pop), and the marble clockwise of it becomes current (rotate
#    left by 1).
#
# Part 2: the same with the last marble 100 times larger (7 million moves;
# the deque makes each O(1)).


def high_score(last):
    circle, scores = deque([0]), [0] * players
    for marble in range(1, last + 1):
        if marble % 23:
            circle.rotate(-1)
            circle.append(marble)
        else:
            circle.rotate(7)
            scores[marble % players] += marble + circle.pop()
            circle.rotate(-1)
    return max(scores)


print("Part 1:", high_score(last))
print("Part 2:", high_score(last * 100))
