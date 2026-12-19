import fileinput
from collections import Counter
from functools import lru_cache
from itertools import product

starts = [int(line.split(": ")[1]) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: play with the deterministic die (1, 2, ..., 100, 1, 2, ...) until a
# score reaches 1000; multiply the loser's score by the number of rolls.
#
# 1. Positions 1..10 wrap around. Working with 0..9 makes the wrap a plain
#    "% 10": position p moving m spaces lands on (p - 1 + m) % 10 + 1.
# 2. The die: the n-th roll (counting from 0) shows n % 100 + 1. A turn takes
#    three rolls, so a turn starting at roll n moves the sum of those three.
# 3. Simulate turn by turn, alternating players, stopping the moment the
#    mover's score reaches 1000. The game is short (under 1,000 rolls), so
#    there is nothing to be clever about.


def practice_game(starts):
    positions, scores = list(starts), [0, 0]
    rolls, player = 0, 0
    while True:
        move = sum(n % 100 + 1 for n in range(rolls, rolls + 3))  # step 2
        rolls += 3
        positions[player] = (positions[player] - 1 + move) % 10 + 1  # step 1
        scores[player] += positions[player]
        if scores[player] >= 1000:
            return scores[1 - player] * rolls
        player = 1 - player


print("Part 1:", practice_game(starts))

# Part 2: with a three-sided die that splits the universe on every roll, and
# a target of 21, count the universes each player wins in.
#
# 4. Far too many universes to visit one by one (the answer is in the
#    hundreds of trillions), but very few distinct situations. Everything
#    that matters about a game in progress is: the player to move's position
#    and score, and the other player's position and score. Positions are
#    1..10 and scores below 21, so there are at most 10 * 21 * 10 * 21 =
#    44,100 situations.
# 5. A turn is three rolls, 27 universes, but only 7 different totals: 3 in
#    1 way, 4 in 3 ways, 5 in 6, 6 in 7, 7 in 6, 8 in 3, 9 in 1. So a turn
#    branches 7 ways, each weighted by how many universes share that total.
# 6. wins(mover, other) gives (universes the mover wins, universes the other
#    wins) from a situation. For each total: move and score; if that reaches
#    21 the mover wins in all those universes; otherwise it's the other
#    player's turn, so call wins with the two players swapped, and swap the
#    answer back. Memoising wins (lru_cache) means each of the 44,100
#    situations is worked out once.

TOTALS = Counter(sum(r) for r in product((1, 2, 3), repeat=3))  # step 5
assert sorted(TOTALS.items()) == [(3, 1), (4, 3), (5, 6), (6, 7), (7, 6), (8, 3), (9, 1)]


@lru_cache(maxsize=None)
def wins(mover, other):  # step 6; each player is (position, score)
    won, lost = 0, 0
    for total, ways in TOTALS.items():
        position = (mover[0] - 1 + total) % 10 + 1
        score = mover[1] + position
        if score >= 21:
            won += ways
        else:
            other_won, mover_won = wins(other, (position, score))
            won += ways * mover_won
            lost += ways * other_won
    return won, lost


print("Part 2:", max(wins((starts[0], 0), (starts[1], 0))))
