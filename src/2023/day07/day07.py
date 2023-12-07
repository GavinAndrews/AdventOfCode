import fileinput
import functools
from collections import Counter

part = 1


class Hand:

    def __init__(self, cards, bid) -> None:
        self.cards = [x for x in cards]
        self.bid = bid
        self.d = Counter(self.cards)
        if part == 1:
            self.v = self.score1()
        else:
            self.v = self.score2()

    def score1(self):
        vs = list(self.d.values())
        if len(vs) == 1 and vs[0] == 5:
            # print("Five of a kind")
            v = 6
        elif len(vs) == 2 and (vs[0] == 4 or vs[1] == 4):
            # print("Four of a kind")
            v = 5
        elif len(vs) == 2 and (vs[0] == 3 or vs[1] == 3):
            # print("Full House")
            v = 4
        elif len(vs) == 3 and (vs[0] == 3 or vs[1] == 3 or vs[2] == 3):
            # print("Three of a kind")
            v = 3
        elif len(vs) == 3 and (
                (vs[0] == 2 and vs[1] == 2) or (vs[0] == 2 and vs[2] == 2) or (vs[1] == 2 and vs[2] == 2)):
            # print("Two Pair")
            v = 2
        elif len(vs) == 4 and (vs[0] == 2 or vs[1] == 2 or vs[2] == 2 or vs[3] == 2):
            # print("One Pair")
            v = 1
        else:
            # print("High Card")
            v = 0
        return v

    def score2(self):

        if "J" in self.d:
            # Apply Jokers
            jokers = self.d["J"]

            if jokers<5:
                del self.d["J"]

                c1 = sorted(self.d, reverse=True, key=self.d.get)[0]
                self.d[c1] += jokers

        return self.score1()


    def __str__(self) -> str:

        labels = ["High Card", "One Pair", "Two Pair", "Three of a kind", "Full House", "Four of a kind",
                  "Five of a kind"]
        return "Hand: " + str(self.cards) + " " + str(self.bid) + " " + str(self.d) + " v=" + str(self.v) + " " + labels[
            self.v]


value_map = dict()
value_map["A"] = 14
value_map["K"] = 13
value_map["Q"] = 12
value_map["J"] = 11 if part == 1 else 1
value_map["T"] = 10
value_map["9"] = 9
value_map["8"] = 8
value_map["7"] = 7
value_map["6"] = 6
value_map["5"] = 5
value_map["4"] = 4
value_map["3"] = 3
value_map["2"] = 2


def compareByCard(cards1, cards2):
    for i in range(0, 5):
        if value_map[cards1[i]] < value_map[cards2[i]]:
            return -1
        if value_map[cards1[i]] > value_map[cards2[i]]:
            return 1
    return 0


def compareByHand(h1, h2):
    if h1.v < h2.v:
        return -1
    if h1.v > h2.v:
        return 1
    return compareByCard(h1.cards, h2.cards)


hands = list()

lines = list(fileinput.input(files="input.txt"))
for l in lines:
    parts = l.strip().split(" ")
    h = Hand(parts[0], int(parts[1]))
    hands.append(h)

sorted_hands = sorted(hands, key=functools.cmp_to_key(compareByHand))

total = 0
for i, h in enumerate(sorted_hands):
    rank = i + 1
    print(f"{rank} {h}")
    total += h.bid * rank

print(total)
