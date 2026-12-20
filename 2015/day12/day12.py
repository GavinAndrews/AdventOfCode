import fileinput
import json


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


if __name__ == '__main__':
    for text, want in [('[1,2,3]', 6), ('{"a":2,"b":4}', 6), ('[[[3]]]', 3), ('{"a":{"b":4},"c":-1}', 3),
                       ('{"a":[-1,1]}', 0), ('[-1,{"a":1}]', 0), ('[]', 0), ('{}', 0)]:
        assert total(json.loads(text)) == want
    for text, want in [('[1,2,3]', 6), ('[1,{"c":"red","b":2},3]', 4), ('{"d":"red","e":[1,2,3,4],"f":5}', 0),
                       ('[1,"red",5]', 6)]:
        assert total(json.loads(text), skip_red=True) == want
    document = json.loads("".join(fileinput.input("input.txt")))
    print("Part 1:", total(document))
    print("Part 2:", total(document, skip_red=True))
