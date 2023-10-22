from itertools import groupby


def check(n, part=1):
    digits = [int(x) for x in str(n)]

    if not all(digits[i] <= digits[i + 1] for i in range(len(digits) - 1)):
        raise ValueError

    repeats = [(len(list(g))) for k, g in groupby(digits)]

    if max(repeats) < 2:
        raise ValueError

    if part == 2:
        if 2 not in repeats:
            raise ValueError

    return n


def part(part_number=1):
    good = 0
    for i in range(307237, 769058 + 1):
        try:
            rc = check(i, part_number)
            good += 1
        except ValueError:
            pass
    print(good)


if __name__ == '__main__':
    part(1)
    part(2)
