import fileinput


class Game:
    def __init__(self, line):
        self.rounds = []

        parts = line.strip().split(":", maxsplit=1)
        self.game_id = int(parts[0][5:])

        self.rounds = list()

        parts2 = parts[1].split(";")
        for p in parts2:
            parts3 = p.split(",")

            terms = dict()
            for q in parts3:
                term = q.strip().split(" ")
                terms[term[1]] = int(term[0])

            self.rounds.append(terms)

    def __str__(self) -> str:
        return f"Game {self.game_id} : "+str(self.rounds)

    def possible(self, constraints):
        good = True
        for r in self.rounds:
            for k, v in r.items():
                if k in constraints:
                    if constraints[k] < v:
                        good = False
                else:
                    good = False
        return good

    def power(self):
        maximums = dict()
        for r in self.rounds:
            for k, v in r.items():
                if k in maximums:
                    maximums[k] = max(maximums[k], v)
                else:
                    maximums[k] = v
        power = 1
        for k, v in maximums.items():
            power *= v
        return power


games = list()

lines = list(fileinput.input(files="input.txt"))
for l in lines:
    g = Game(l)
    games.append(g)


constraints = dict()
constraints['red'] = 12
constraints['green'] = 13
constraints['blue'] = 14

sum = 0
psum = 0

for g in games:
    print(g)
    print(g.possible(constraints))
    print(g.power())
    psum += g.power()
    if g.possible(constraints):
        sum += g.game_id

print(f"Sum {sum}")
print(f"Power {psum}")