import fileinput
import itertools
import re

boss_hp, boss_damage, boss_armor = map(int, re.findall(r"\d+", "".join(fileinput.input("input.txt"))))
PLAYER_HP = 100

# The shop: (cost, damage, armor).
WEAPONS = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]
ARMOR = [(13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5)]
RINGS = [(25, 1, 0), (50, 2, 0), (100, 3, 0), (20, 0, 1), (40, 0, 2), (80, 0, 3)]
NOTHING = (0, 0, 0)

# Part 1: the least gold that still wins the fight.
#
# 1. Exactly one weapon, at most one armor, at most two different rings:
#    5 x 6 x 22 = 660 loadouts, so try them all.
# 2. Each hit does max(1, damage - armor). The player hits first, so the
#    player wins if killing the boss takes no more turns than the boss
#    needs to kill the player: ceil(boss_hp / hit) <= ceil(player_hp / hit).
#
# Part 2: the most gold that still loses. Same loadouts, other side.


def turns_to_kill(hp, hit):
    return -(-hp // max(1, hit))


wins, losses = [], []
for weapon in WEAPONS:
    for armor in [NOTHING] + ARMOR:
        for rings in [()] + [(r,) for r in RINGS] + list(itertools.combinations(RINGS, 2)):
            cost, damage, defence = map(sum, zip(weapon, armor, *rings))
            won = turns_to_kill(boss_hp, damage - boss_armor) <= turns_to_kill(PLAYER_HP, boss_damage - defence)  # step 2
            (wins if won else losses).append(cost)
print("Part 1:", min(wins))
print("Part 2:", max(losses))
