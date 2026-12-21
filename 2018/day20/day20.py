from collections import deque

# Part 1: the regex ^...$ describes every route through a grid of rooms:
# letters are steps N, E, S or W through a door, and (a|b|c) offers a choice
# of branches, one of which may be empty. Which room needs the most doors to
# reach from the start, and how many doors is that?
#
# 1. Walk the regex once, left to right, keeping the set of rooms the routes
#    could have reached so far (starting with just the start room). A letter
#    moves every room in the set one step and records the door it went
#    through, both ways round.
# 2. "(" pushes the current set, and a fresh set to collect each branch's
#    ends, onto a stack. "|" adds the branch just finished to the collected
#    ends and starts the next branch from the pushed set again. ")" adds the
#    last branch and carries on from all the ends together.
# 3. Then a breadth-first search through the doors gives every room's
#    distance from the start.
#
# Part 2: how many rooms are at least 1000 doors away?

STEPS = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}


def locate_doors(text):
    """Every door as (x, y, x2, y2), once each way round."""
    doors = set()
    here = {(0, 0)}
    stack = []  # (rooms at the "(", ends collected so far)
    for ch in text.strip().strip("^$"):
        if ch in STEPS:  # step 1
            dx, dy = STEPS[ch]
            moved = set()
            for x, y in here:
                doors.add((x, y, x + dx, y + dy))
                doors.add((x + dx, y + dy, x, y))
                moved.add((x + dx, y + dy))
            here = moved
        elif ch == "(":  # step 2
            stack.append((here, set()))
        elif ch == "|":
            start, ends = stack[-1]
            ends |= here
            here = start
        elif ch == ")":
            start, ends = stack.pop()
            here = ends | here
    return doors


def search(doors):  # step 3
    exits = {}
    for x, y, x2, y2 in doors:
        exits.setdefault((x, y), []).append((x2, y2))
    distances = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        room = queue.popleft()
        for nxt in exits.get(room, []):
            if nxt not in distances:
                distances[nxt] = distances[room] + 1
                queue.append(nxt)
    return distances


def solve(path):
    """The furthest room's door count, and how many rooms are at least 1000 doors away."""
    with open(path) as f:
        distances = search(locate_doors(f.readline()))
    return max(distances.values()), sum(d >= 1000 for d in distances.values())


if __name__ == '__main__':
    for name, furthest in (("test.txt", 3), ("test2.txt", 10), ("test3.txt", 18), ("test4.txt", 23), ("test5.txt", 31)):
        assert solve(name)[0] == furthest, name
    part1, part2 = solve("input.txt")
    print("Part 1:", part1)
    print("Part 2:", part2)
