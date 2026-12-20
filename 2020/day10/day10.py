import re
from math import prod, comb

INPUT_FILE = 'input.txt'


def part1(sorted_numbers):
    all_adapters = sorted_numbers
    all_adapters = [0] + all_adapters + [all_adapters[-1] + 3]
    return prod(map(sum, zip(
        *((b - a == 1, b - a == 3) for a, b in zip(all_adapters, all_adapters[1:]))
    )))


def part2(sorted_numbers):
    all_adapters = sorted_numbers
    all_adapters = [0] + all_adapters + [all_adapters[-1] + 3]
    differences = (b - a for a, b in zip(all_adapters, all_adapters[1:]))
    group_lengths = map(len, re.findall(r'(1{2,})', ''.join(map(str, differences))))
    return prod([1 + comb(length - 1, 1) + comb(length - 1, 2) for length in group_lengths])


numbers = list()
with open(INPUT_FILE) as fp:
    for cnt, line in enumerate(fp):
        line = line.strip()
        numbers.append(int(line))
sorted_numbers = sorted(numbers)
print(part1(sorted_numbers))
print(part2(sorted_numbers))
print(sorted_numbers)
