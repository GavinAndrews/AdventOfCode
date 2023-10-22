import itertools
from collections import deque

def part1():
    INPUT_FILE = 'input.txt'
    n = 25

    numbers = deque()
    with open(INPUT_FILE) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            numbers.append(int(line))

    #print(numbers)


    keys = deque(itertools.islice(numbers, 0, n))
    numbers = deque(itertools.islice(numbers, n, len(numbers)))

    #print (keys)
    #print(numbers)

    while len(numbers)>0:

        candidate = numbers.popleft()

        found = False
        for x,y in itertools.permutations(keys, 2):
            z = x+y
            if candidate == z:
                found=True
                break

        #print(f"Candidate: {candidate} Keys: {keys} Found: {found}")
        if not found:
            print(f"Part1 Solution: {candidate}")
            break

        keys.popleft()
        keys.append(candidate)

def part2():
    target = 373803594
    INPUT_FILE = 'input.txt'
    n = 25

    numbers = deque()
    with open(INPUT_FILE) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            numbers.append(int(line))

    for i in range(0, len(numbers)):
        for n in range(2, len(numbers)-i):
            subset = list(itertools.islice(numbers, i, i+n))
            total = sum(subset)
            if total == target:
                print(f"Found: {subset}")
                n1 = min(subset)
                n2 = max(subset)
                print(f"min {n1} max {n2} sum {n1+n2}")
                print(f"Part2 Solution: {n1+n2}")
                break


print(part1())
print(part2())
