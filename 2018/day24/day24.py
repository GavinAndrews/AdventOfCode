import re
from dataclasses import dataclass, field

# Part 1: the immune system and an infection fight, each as groups of
# identical units. Fight until one side is gone: how many units are left?
#
# 1. A group's effective power is its units times their damage. Damage dealt
#    to a group that is weak to the attack type is doubled, and nothing is
#    dealt to one that is immune to it.
# 2. Each round has two phases. Target selection: groups choose in order of
#    effective power (then initiative), each taking the enemy group it would
#    damage most (ties: the larger effective power, then the higher
#    initiative) that nobody has chosen yet, and none if it can do no
#    damage. Attacks: in initiative order, each living group attacks its
#    target, killing only whole units, with the units it has left by then.
# 3. If a round kills nothing the fight can never end: a stalemate.
#
# Part 2: the smallest boost to every immune group's damage that lets the
# immune system win. How many units does it have left?
#
# 4. Try boosts 0, 1, 2 ... A stalemate is not a win, and a bigger boost
#    does not always help (stalemates come and go), so try each in turn.


@dataclass
class Group:
    id: str
    side: int  # 0 immune system, 1 infection
    n: int
    hp: int
    dmg: int
    dtyp: str
    init: int
    weak: set = field(default_factory=set)
    immune: set = field(default_factory=set)

    def power(self):
        return self.n * self.dmg

    def damage_to(self, other):  # step 1
        if self.dtyp in other.immune:
            return 0
        return self.power() * (2 if self.dtyp in other.weak else 1)


LINE = re.compile(r"(\d+) units each with (\d+) hit points (?:\((.*)\) )?"
                  r"with an attack that does (\d+) (\w+) damage at initiative (\d+)")


def read_groups(path):
    groups, side, count = [], 0, 0
    for line in open(path):
        if line.startswith("Immune System"):
            side, count = 0, 0
        elif line.startswith("Infection"):
            side, count = 1, 0
        elif m := LINE.match(line.strip()):
            n, hp, traits, dmg, dtyp, init = m.groups()
            weak, immune = set(), set()
            for part in (traits or "").split("; "):
                if part:
                    kind, _, types = part.split(" ", 2)
                    (weak if kind == "weak" else immune).update(types.split(", "))
            count += 1
            groups.append(Group(f"{['System', 'Infection'][side]}_{count}", side, int(n), int(hp),
                                int(dmg), dtyp, int(init), weak, immune))
    return groups


# fight returns "immune", "infection" or "stalemate", and the units left; if
# trace is a list, every group's units (in the input's order) are appended to
# it before the first round and after each one
def fight(groups, boost=0, trace=None):
    groups = [Group(g.id, g.side, g.n, g.hp, g.dmg + (boost if g.side == 0 else 0), g.dtyp, g.init, g.weak, g.immune)
              for g in groups]
    order = list(groups)
    if trace is not None:
        trace.append([g.n for g in order])
    while len({g.side for g in groups}) == 2:
        targets, taken = {}, set()
        for g in sorted(groups, key=lambda g: (-g.power(), -g.init)):  # step 2: selection
            options = [e for e in groups if e.side != g.side and e.id not in taken and g.damage_to(e) > 0]
            if options:
                best = max(options, key=lambda e: (g.damage_to(e), e.power(), e.init))
                targets[g.id] = best
                taken.add(best.id)
        killed = 0
        for g in sorted(groups, key=lambda g: -g.init):  # step 2: attacks
            if g.n > 0 and g.id in targets:
                t = targets[g.id]
                k = min(t.n, g.damage_to(t) // t.hp)
                t.n -= k
                killed += k
        groups = [g for g in groups if g.n > 0]
        if trace is not None:
            trace.append([g.n for g in order])
        if not killed:  # step 3
            return "stalemate", sum(g.n for g in groups)
    return ("immune" if groups[0].side == 0 else "infection"), sum(g.n for g in groups)


def smallest_boost(groups):  # step 4
    boost = 0
    while True:
        winner, left = fight(groups, boost)
        if winner == "immune":
            return boost, left
        boost += 1


if __name__ == '__main__':
    example = read_groups("test.txt")
    assert fight(example) == ("infection", 5216) and fight(example, 1570) == ("immune", 51)
    groups = read_groups("input.txt")
    print("Part 1:", fight(groups)[1])
    print("Part 2:", smallest_boost(groups)[1])
