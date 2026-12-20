import fileinput
import json

document = json.loads("".join(fileinput.input("input.txt")))

# Part 1: the sum of every number in the JSON document.
#
# 1. Walk the parsed structure recursively: numbers count, lists and objects
#    add up their contents (for objects, the values: keys are strings),
#    strings count 0.
#
# Part 2: the same, but ignore any object (and everything inside it) that
# has "red" as one of its values. Arrays containing "red" still count.
#
# 2. One flag: when skipping red, an object with "red" among its values
#    adds 0.


def total(node, skip_red=False):
    if isinstance(node, int):
        return node
    if isinstance(node, list):
        return sum(total(x, skip_red) for x in node)
    if isinstance(node, dict):
        if skip_red and "red" in node.values():  # step 2
            return 0
        return sum(total(x, skip_red) for x in node.values())
    return 0


print("Part 1:", total(document))
print("Part 2:", total(document, skip_red=True))
