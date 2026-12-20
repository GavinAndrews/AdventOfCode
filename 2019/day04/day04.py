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
    low, high = map(int, open("input.txt").read().strip().split("-"))
    for i in range(low, high + 1):
        try:
            rc = check(i, part_number)
            good += 1
        except ValueError:
            pass
    return good


def valid(n, part_number=1):
    try:
        check(n, part_number)
        return True
    except ValueError:
        return False


if __name__ == '__main__':
    # the puzzle's examples
    assert [valid(n) for n in (111111, 223450, 123789)] == [True, False, False]
    assert [valid(n, 2) for n in (112233, 123444, 111122)] == [True, False, True]
    print(f"Part 1: {part(1)}")
    print(f"Part 2: {part(2)}")
