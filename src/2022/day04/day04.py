import fileinput
import re

lines = list(fileinput.input(files="input.txt"))
#lines = list(fileinput.input(files="test.txt"))

def part_1():
    global p
    overlaps = 0
    for l in lines:
        z = re.match("(\d+)\-(\d+),(\d+)\-(\d+)", l.strip())
        p = list(map(int, z.groups()))
        a, b, c, d = p

        p1 = (a, b)
        p2 = (c, d)

        if p2[0] < p1[0]:
            p3 = p1
            p1 = p2
            p2 = p3

        if p2[0] == p1[0] and p2[1] > p1[1]:
            p3 = p1
            p1 = p2
            p2 = p3

        #print(p1, p2)
        if p1[1] >= p2[1]:
            #print("full overlap")
            overlaps = overlaps + 1
    print(overlaps)
    return overlaps


def part_2():
    global p
    overlaps = 0
    for l in lines:
        z = re.match("(\d+)\-(\d+),(\d+)\-(\d+)", l.strip())
        p = list(map(int, z.groups()))
        a, b, c, d = p

        p1 = (a, b)
        p2 = (c, d)

        if p2[0] < p1[0]:
            p3 = p1
            p1 = p2
            p2 = p3

        if p2[0] == p1[0] and p2[1] > p1[1]:
            p3 = p1
            p1 = p2
            p2 = p3

        #print(p1, p2)
        if p1[1] >= p2[0]:
            #print("partial overlap")
            overlaps = overlaps + 1
    print(overlaps)
    return overlaps


assert part_1() == 490
assert part_2() == 921
