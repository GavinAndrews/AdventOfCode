import fileinput
from collections import Counter
from math import prod

lines = list(fileinput.input(files="input.txt"))

colour_index = {c: i for i, c in enumerate("roygbv")}

current_position = 0

for c in lines[0].strip():
    n = colour_index[c]
    steps = (n - current_position) % 6 or 6
    current_position += steps

# Part 1
print(current_position)

original = Counter(lines[0].strip())
print(original)

def steps_to(c, position):
    return (colour_index[c] - position) % 6 or 6


def choose_best(remaining, position):
    """Pick the colour that moves us furthest from where we are now."""
    return max(remaining, key=lambda c: steps_to(c, position))


current_position = 0
remaining = original.copy()
order = []

while remaining:
    c = choose_best(remaining, current_position)
    current_position += steps_to(c, current_position)
    order.append(c)
    remaining[c] -= 1
    if remaining[c] == 0:
        del remaining[c]


# Part 2
print("".join(order))
print(current_position)




