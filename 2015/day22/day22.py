import fileinput
import heapq
import re



def read_boss(name):
    boss_hp, boss_damage = map(int, re.findall(r"\d+", "".join(fileinput.input(name))))
    return boss_hp, boss_damage

# Spells: name -> (mana cost, effect turns or 0 for instant).
SPELLS = {"missile": (53, 0), "drain": (73, 0), "shield": (113, 6), "poison": (173, 6), "recharge": (229, 5)}

# Part 1: the least mana you can spend and still win.
#
# 1. A fight state is (your hp, your mana, boss hp, turns left on shield,
#    poison and recharge). Mana spent only ever goes up, so Dijkstra's
#    search, ordered by mana spent, reaches a winning state first at the
#    cheapest total.
# 2. One round = your turn then the boss's turn. Effects tick at the start
#    of both turns: shield gives 7 armor, poison does 3 damage, recharge
#    gives 101 mana. You may not cast a spell whose effect is still running
#    (after this turn's tick), or one you can't afford.
# 3. The boss is dead as soon as its hp hits 0, at any point in the round.
#    A dead boss goes back into the queue as a finished fight, and the
#    answer is the first finished fight popped: returning as soon as one is
#    found could miss a cheaper one still waiting in the queue.
#
# Part 2: hard mode: you lose 1 hp at the start of each of your turns, before
# the effects, and die if that takes you to 0.


def least_mana(boss_hp, boss_damage, hard, hp=50, mana=500):
    """The least mana that wins, and the spells cast, in order."""
    start = (hp, mana, boss_hp, 0, 0, 0)
    heap, seen = [(0, start, ())], set()
    while heap:
        spent, state, spells = heapq.heappop(heap)
        if state in seen:
            continue
        seen.add(state)
        hp, mana, boss, shield, poison, recharge = state
        if boss <= 0:  # step 3: a win only counts once it is the cheapest thing left in the queue
            return spent, list(spells)
        if hard:
            hp -= 1
            if hp <= 0:
                continue
        # effects at the start of your turn (step 2)
        if poison:
            boss -= 3
        if recharge:
            mana += 101
        shield, poison, recharge = max(0, shield - 1), max(0, poison - 1), max(0, recharge - 1)
        if boss <= 0:
            heapq.heappush(heap, (spent, (hp, mana, 0, shield, poison, recharge), spells))
            continue
        for name, (cost, turns) in SPELLS.items():
            if cost > mana or (name == "shield" and shield) or (name == "poison" and poison) or (name == "recharge" and recharge):
                continue
            h, m, b, s, p, r = hp, mana - cost, boss, shield, poison, recharge
            if name == "missile":
                b -= 4
            elif name == "drain":
                b -= 2
                h += 2
            elif name == "shield":
                s = turns
            elif name == "poison":
                p = turns
            else:
                r = turns
            if b <= 0:  # step 3
                heapq.heappush(heap, (spent + cost, (h, m, 0, s, p, r), spells + (name,)))
                continue
            # the boss's turn: effects tick, then it attacks
            armor = 7 if s else 0
            if p:
                b -= 3
            if r:
                m += 101
            s, p, r = max(0, s - 1), max(0, p - 1), max(0, r - 1)
            if b <= 0:
                heapq.heappush(heap, (spent + cost, (h, m, 0, s, p, r), spells + (name,)))
                continue
            h -= max(1, boss_damage - armor)
            if h > 0:
                heapq.heappush(heap, (spent + cost, (h, m, b, s, p, r), spells + (name,)))


if __name__ == '__main__':
    # The puzzle's two example fights: you have 10 hp and 250 mana, the boss does 8 damage.
    assert least_mana(13, 8, False, 10, 250) == (226, ["poison", "missile"])
    assert least_mana(14, 8, False, 10, 250) == (641, ["recharge", "shield", "drain", "poison", "missile"])
    boss_hp, boss_damage = read_boss("input.txt")
    print("Part 1:", least_mana(boss_hp, boss_damage, False)[0])
    print("Part 2:", least_mana(boss_hp, boss_damage, True)[0])
