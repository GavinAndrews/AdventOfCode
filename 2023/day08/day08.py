import fileinput
import math
import re

part = 2


class Node:

    def __init__(self, name, left, right):
        self.name = name
        self.left = left
        self.right = right


lines = list(fileinput.input(files="input.txt"))

moves = [x for x in lines[0].strip()]

nodes = dict()

for l in lines[2:]:
    print(l.strip())
    parts = re.split("^(.*) = \((.*), (.*)\)$", l.strip())
    name = parts[1]
    left = parts[2]
    right = parts[3]

    node = Node(name, left, right)
    nodes[name] = node

start_nodes = list()
for n in nodes.values():
    if (n.name == "AAA" and part == 1) or (n.name[-1] == "A" and part == 2):
        start_nodes.append(n)

numbers = list()

for current_node in start_nodes:
    move_count = 0

    try:
        while True:
            for move in moves:
                if move == "L":
                    current_node = nodes[current_node.left]
                else:
                    current_node = nodes[current_node.right]
                move_count += 1

                if (current_node.name == "ZZZ" and part == 1) or (current_node.name[-1] == "Z" and part == 2):
                    raise StopIteration

    except StopIteration:
        pass

    numbers.append(move_count)


# Function to calculate the LCM of two numbers
def lcm(a, b):
    return abs(a * b) // math.gcd(a, b)


# Function to calculate the LCM of a list of numbers
def find_lcm(numbers):
    result = 1
    for num in numbers:
        result = lcm(result, num)
    return result


# Calculate the LCM of the given numbers
result = find_lcm(numbers)

print("The lowest number divisible by", ", ".join(map(str, numbers)), "is:", result)
