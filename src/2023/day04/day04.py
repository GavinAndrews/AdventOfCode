import fileinput


class Card:
    def __init__(self, text) -> None:
        parts1 = text.split(":")
        self.n = int(parts1[0][4:])
        parts2 = parts1[1].split("|")
        card_numbers = set()
        for card_number in parts2[0].strip().split(" "):
            if len(card_number) == 0:
                continue
            card_numbers.add(int(card_number))
        called_numbers = set()
        for called_number in parts2[1].strip().split(" "):
            if len(called_number) == 0:
                continue
            called_numbers.add(int(called_number))
        self.card_numbers = card_numbers
        self.called_numbers = called_numbers
        matching = 0
        for n in self.card_numbers:
            if n in self.called_numbers:
                matching += 1
        if matching <= 1:
            score = matching
        else:
            score = 2 ** (matching - 1)
        self.score = score
        self.match_count = matching

    def __str__(self) -> str:
        return f"Card {self.n} CardNumbers={self.card_numbers},Called={self.called_numbers},Score={self.score}," \
               f"Matches={self.match_count} "


lines = list(fileinput.input(files="input.txt"))

cards = list()
for line in lines:
    cards.append(Card(line.strip()))

total = 0
for c in cards:
    total += c.score

print(f"Sum {total}")

counts = []
for i in range(0, len(cards)):
    counts.append(1)

total = 0
for i in range(0, len(cards)):
    total += counts[i]
    if cards[i].match_count > 0:
        for j in range(0, cards[i].match_count):
            if (i + j + 1) < len(cards):
                counts[i + j + 1] += counts[i]

print(f"CardCount {total}")
