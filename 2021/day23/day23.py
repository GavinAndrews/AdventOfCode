import fileinput
import heapq

lines = [line.rstrip("\n") for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the least energy to sort the amphipods into their rooms.
#
# 1. A state is the hallway (11 spaces) and the four rooms, each read from
#    the top (next to the hallway) down. The rooms' doors are at hallway
#    positions 2, 4, 6 and 8; room i belongs to type "ABCD"[i]. Moving costs
#    1, 10, 100 or 1000 energy a step for A, B, C, D.
# 2. The rules leave only a few kinds of useful move, each from one resting
#    place to another in one go (no stopping half-way matters):
#    - out of a room: the top amphipod of a room that still holds anyone
#      who doesn't belong there walks up and along to a free hallway space,
#      never one of the four door spaces;
#    - home: an amphipod (in the hallway, or on top of another room) walks
#      to its own room, but only once that room holds nothing but its own
#      type; it goes to the deepest free space.
#    Either way, every hallway space it passes must be free.
# 3. Moving out of a room an amphipod that is already home, with only its
#    own type below, never helps, so those moves are left out. The rules
#    also mean a hallway amphipod can only ever move home.
# 4. That makes the states a graph with energy as the edge weight, so the
#    least energy is a shortest path: Dijkstra's algorithm from the start
#    to the sorted state, with a heap. (networkx would need the whole graph
#    built first; here the states are found as the search reaches them.)
# 5. The cost of a move is steps * energy per step, where steps are the
#    vertical steps out of a room (depth + 1), along the hallway, and down
#    into the target room (depth + 1).

ENERGY = {"A": 1, "B": 10, "C": 100, "D": 1000}
DOORS = (2, 4, 6, 8)
STOPS = [i for i in range(11) if i not in DOORS]


def parse(lines):
    rows = [[c for c in line if c in "ABCD"] for line in lines[2:]]
    rows = [r for r in rows if r]
    rooms = tuple(tuple(row[i] for row in rows) for i in range(4))
    return ("." * 11, rooms)


def clear(hall, a, b):
    """Every hallway space strictly between a and b, and b itself, is free."""
    step = 1 if b > a else -1
    return all(hall[i] == "." for i in range(a + step, b + step, step))


def moves(state):  # steps 2, 3 and 5
    hall, rooms = state

    def home_ready(kind):
        return all(c in (".", kind) for c in rooms["ABCD".index(kind)])

    def go_home(kind, start, steps_so_far, hall2, rooms2):
        r = "ABCD".index(kind)
        if not home_ready(kind) or not clear(hall2, start, DOORS[r]):
            return None
        room = rooms2[r]
        d = max(i for i, c in enumerate(room) if c == ".")
        new_room = room[:d] + (kind,) + room[d + 1:]
        cost = (steps_so_far + abs(DOORS[r] - start) + d + 1) * ENERGY[kind]
        return cost, (hall2, rooms2[:r] + (new_room,) + rooms2[r + 1:])

    # hallway -> home
    for h, kind in enumerate(hall):
        if kind != ".":
            hall2 = hall[:h] + "." + hall[h + 1:]
            found = go_home(kind, h, 0, hall2, rooms)
            if found:
                yield found
    # room -> hallway, or room -> home
    for r, room in enumerate(rooms):
        kind = "ABCD"[r]
        if all(c in (".", kind) for c in room):
            continue  # step 3: nobody here needs to leave
        d = next(i for i, c in enumerate(room) if c != ".")
        mover = room[d]
        rooms2 = rooms[:r] + (room[:d] + (".",) + room[d + 1:],) + rooms[r + 1:]
        up = d + 1  # steps up to the hallway
        if mover != kind:  # straight into its own room, if it is ready
            found = go_home(mover, DOORS[r], up, hall, rooms2)
            if found:
                yield found
        for h in STOPS:
            if clear(hall, DOORS[r], h):
                hall2 = hall[:h] + mover + hall[h + 1:]
                yield (up + abs(h - DOORS[r])) * ENERGY[mover], (hall2, rooms2)


def least_energy(start):  # step 4
    depth = len(start[1][0])
    goal = ("." * 11, tuple((k,) * depth for k in "ABCD"))
    best = {start: 0}
    heap = [(0, start)]
    while heap:
        cost, state = heapq.heappop(heap)
        if state == goal:
            return cost
        if cost > best[state]:
            continue
        for step_cost, nxt in moves(state):
            c = cost + step_cost
            if c < best.get(nxt, float("inf")):
                best[nxt] = c
                heapq.heappush(heap, (c, nxt))
    raise ValueError("cannot be sorted")


print("Part 1:", least_energy(parse(lines)))

# Part 2: unfold the diagram. Two more rows go between the first and second
# rows of amphipods, making each room 4 deep.
#
# 6. Insert the two lines and solve again. Nothing above assumed a depth of
#    2 (the depth is read from the rooms), so the same search works. The
#    state space is much bigger, so it takes longer.

UNFOLDED = ["  #D#C#B#A#", "  #D#B#A#C#"]
print("Part 2:", least_energy(parse(lines[:3] + UNFOLDED + lines[3:])))
