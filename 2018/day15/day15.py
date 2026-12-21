import fileinput
from collections import deque
from itertools import count

# Part 1: elves (E) and goblins (G) fight in a cave. Each round every unit,
# in reading order, moves one step towards the nearest enemy and then
# attacks. What is the number of full rounds times the hit points left?
#
# 1. Positions are (row, column) tuples, so sorting them gives reading order,
#    and every tie in the rules is broken by reading order.
# 2. A unit's turn: if no enemies are left, combat ends at once (the round is
#    not counted). If it is not next to an enemy, it moves: a breadth-first
#    search from the unit gives the distance to every square it can reach;
#    the goal is the nearest square next to an enemy (reading order breaks
#    ties). A second search, from that goal, gives the distance back from
#    every square, and the unit steps to the neighbour closest to the goal,
#    again reading order first.
# 3. Then, if next to an enemy, it attacks the adjacent enemy with the fewest
#    hit points (reading order first). Units start with 200 hit points and
#    are removed when they reach 0.
#
# Part 2: give the elves the least attack power (goblins stay at 3) with
# which they win without a single elf dying, and give that fight's outcome.
#
# 4. Try attack 4, 5, 6 ... and stop a fight early, by raising ElfDied, as
#    soon as an elf dies.

STEPS = ((-1, 0), (0, -1), (0, 1), (1, 0))  # neighbours in reading order


class ElfDied(Exception):
    pass


class Unit:
    def __init__(self, team, position):
        self.team = team
        self.position = position
        self.hp = 200


def neighbours(p):
    return [(p[0] + dr, p[1] + dc) for dr, dc in STEPS]


def distances(start, blocked):
    """Breadth-first search: the distance to every open square reachable from start."""
    seen = {start: 0}
    queue = deque([start])
    while queue:
        p = queue.popleft()
        for q in neighbours(p):
            if q not in seen and q not in blocked:
                seen[q] = seen[p] + 1
                queue.append(q)
    return seen


class Model:
    def __init__(self, lines, elf_attack=None):
        self.elf_attack = elf_attack
        self.walls = set()
        self.units = []
        self.rounds = 0
        for r, line in enumerate(lines):
            for c, ch in enumerate(line.rstrip("\n")):
                if ch == "#":
                    self.walls.add((r, c))
                elif ch in "EG":
                    self.units.append(Unit(ch, (r, c)))

    def alive(self):
        return [u for u in self.units if u.hp > 0]

    def move(self, unit, enemies):  # step 2
        blocked = self.walls | {u.position for u in self.alive() if u is not unit}
        enemy_at = {e.position for e in enemies}
        if any(q in enemy_at for q in neighbours(unit.position)):
            return
        goals = {q for e in enemies for q in neighbours(e.position) if q not in blocked}
        reach = distances(unit.position, blocked)
        reachable = [(reach[g], g) for g in goals if g in reach]
        if not reachable:
            return
        _, goal = min(reachable)
        back = distances(goal, blocked)
        options = [(back[q], q) for q in neighbours(unit.position) if q in back]
        unit.position = min(options)[1]

    def attack(self, unit, enemies):  # step 3
        near = [e for e in enemies if e.position in neighbours(unit.position)]
        if not near:
            return
        victim = min(near, key=lambda e: (e.hp, e.position))
        victim.hp -= self.elf_attack if (unit.team == "E" and self.elf_attack) else 3
        if victim.hp <= 0 and victim.team == "E" and self.elf_attack:
            raise ElfDied  # step 4

    # step plays one round; it returns False if combat ended during it
    def step(self):
        for unit in sorted(self.alive(), key=lambda u: u.position):
            if unit.hp <= 0:
                continue
            enemies = [u for u in self.alive() if u.team != unit.team]
            if not enemies:
                return False
            self.move(unit, enemies)
            self.attack(unit, enemies)
        self.rounds += 1
        return True

    # run fights to the end; it returns the full rounds played and the hit points left
    def run(self):
        while self.step():
            pass
        return self.rounds, sum(u.hp for u in self.alive())


def part1(lines):
    rounds, hp = Model(lines).run()
    return rounds * hp


# part 2: returns the outcome and the elves' attack power
def part2(lines):
    for elf_attack in count(4):
        try:
            rounds, hp = Model(lines, elf_attack).run()
            return rounds * hp, elf_attack
        except ElfDied:
            pass


if __name__ == '__main__':
    examples = {"test.txt": (27730, (4988, 15)), "test2.txt": (36334, None), "test3.txt": (39514, (31284, 4)),
                "test4.txt": (27755, (3478, 15)), "test5.txt": (28944, (6474, 12)), "test6.txt": (18740, (1140, 34))}
    for name, (one, two) in examples.items():
        lines = list(open(name))
        assert part1(lines) == one, name
        assert two is None or part2(lines) == two, name
    lines = list(fileinput.input(files="input.txt"))
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines)[0])
