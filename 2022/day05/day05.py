import fileinput
import re
from collections import deque

lines = list(fileinput.input(files="input.txt"))
#lines = list(fileinput.input(files="test.txt"))

num_stacks = None

for l in lines:
    if l.find(" 1") == 0:
        slist = list(map(lambda s: int(s), filter(None, l.strip().split(" "))))
        num_stacks = max(slist)
        break


def part_1():
    global l, n, p
    stacks = []
    for i in range(0, num_stacks):
        stacks.append(deque())
    for l in lines:
        l = l.rstrip() + "*"
        if l.find(" 1") == 0:
            break
        n = 0
        for i in range(0, len(l), 4):
            block = l[i:i + 4]
            if len(block) > 0 and block[0] == '[':
                stacks[n].append(block[1])
            n = n + 1
    print(stacks)
    for l in lines:
        if l.find("move") == 0:
            l = l.rstrip()
            print(l)
            z = re.match("move (\d+) from (\d+) to (\d+)", l.strip())
            p = list(map(int, z.groups()))
            a, b, c = p
            for i in range(0, a):
                print(stacks)
                block = stacks[b - 1].popleft()
                stacks[c - 1].appendleft(block)
    print(stacks)
    result = ""
    for s in stacks:
        result = result + s[0]
    print(result)
    return result


def part_2():
    global l, n, p
    stacks = []
    for i in range(0, num_stacks):
        stacks.append(deque())
    for l in lines:
        l = l.rstrip() + "*"
        if l.find(" 1") == 0:
            break
        n = 0
        for i in range(0, len(l), 4):
            block = l[i:i + 4]
            if len(block) > 0 and block[0] == '[':
                stacks[n].append(block[1])
            n = n + 1
    print(stacks)
    for l in lines:
        if l.find("move") == 0:
            l = l.rstrip()
            print(l)
            z = re.match("move (\d+) from (\d+) to (\d+)", l.strip())
            p = list(map(int, z.groups()))
            a, b, c = p
            print(stacks)
            blocks = [stacks[b - 1].popleft() for _i in range(a)]
            for b in reversed(blocks):
                stacks[c - 1].appendleft(b)
    print(stacks)
    result = ""
    for s in stacks:
        result = result + s[0]
    print(result)
    return result


assert part_1()=="CNSZFDVLJ"
assert part_2()=="QNDWLMGNS"