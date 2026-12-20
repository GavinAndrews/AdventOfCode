def step(scores, i, j):
    # sum the current scores
    s = scores[i] + scores[j]
    # the sum will be at most 9 + 9 = 18, so we can just check for a leading 1
    if s >= 10:
        scores.append(1)
    scores.append(s % 10)
    # move the elves to their new positions
    i = (i + scores[i] + 1) % len(scores)
    j = (j + scores[j] + 1) % len(scores)
    return (i, j)

# part 1: the ten scores after the first n recipes
def part1(n):
    scores, i, j = [3, 7], 0, 1 # initial condition
    # loop until we've scored enough recipes
    while len(scores) < n + 10:
        i, j = step(scores, i, j)
    return ''.join(map(str, scores[n:n+10]))


# part 2: how many recipes come before the digits of pattern first appear
# (pattern is a string, so a leading zero such as 01245 is kept)
def part2(pattern):
    scores, i, j = [3, 7], 0, 1 # initial condition
    # extract the individual digits from our input
    digits = list(map(int, pattern))
    while True:
        i, j = step(scores, i, j)
        # check if the last N digits match our input
        # we need to check both the ultimate and penultimate index
        # since we might have added two new recipes in the most recent step
        if scores[-len(digits)-1:-1] == digits:
            return len(scores) - len(digits) - 1
        if scores[-len(digits):] == digits:
            return len(scores) - len(digits)


if __name__ == '__main__':
    for n, after in ((9, "5158916779"), (5, "0124515891"), (18, "9251071085"), (2018, "5941429882")):
        assert part1(n) == after
        assert part2(after[:5]) == n
    seed = open("input.txt").read().strip()
    print(part1(int(seed)))
    print(part2(seed))
