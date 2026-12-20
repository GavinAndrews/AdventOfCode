import fileinput

lines = list(fileinput.input(files="input.txt"))
# lines = list(fileinput.input(files="test.txt"))

def score(c):
    if 'a' <= c <= 'z':
        return ord(c) - ord('a') + 1
    else:
        return ord(c) - ord('A') + 27


def part_1():
    total = 0
    for l in lines:
        s = l.strip()
        s1 = set(s[0:int(len(s) / 2)])
        s2 = set(s[int(len(s) / 2):])
        intersection = s1.intersection(s2)
        priority = score(list(intersection)[0])
        print(f"{s} {s1} {s2} {priority}")
        total = total + priority
    print(total)
    return total


def threes(lines):
    for i in range(0, len(lines), 3):
        l1 = lines[i].strip()
        l2 = lines[i + 1].strip()
        l3 = lines[i + 2].strip()
        yield set(l1), set(l2), set(l3)


def part_2():
    total = 0
    for x, y, z in threes(lines):
        intersection = z.intersection(x.intersection(y))
        priority = score(list(intersection)[0])
        total = total + priority
    print(total)
    return total


assert part_1() == 7821
assert part_2() == 2752
