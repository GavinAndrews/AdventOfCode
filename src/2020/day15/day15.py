def parse_file(fname):
    with open(fname) as fp:
        for cnt, line in enumerate(fp):
            parts = line.split(",")
            print(parts)
            input_numbers = list(map(lambda s: int(s), parts))
    return input_numbers


def parts(starting_numbers, part_number=1):
    numbers_previously_seen_turn = {}
    numbers_last_seen_turn = {}

    # Set up
    last_number = None
    new_number = False

    turn = 0
    for n in starting_numbers:
        turn = turn + 1
        if n in numbers_last_seen_turn:
            numbers_previously_seen_turn[n] = numbers_last_seen_turn[n]
            numbers_last_seen_turn[n] = turn
            new_number = False
        else:
            numbers_last_seen_turn[n] = turn
            new_number = True

        last_number = n

    limit = 2020 if part_number == 1 else 30000000
    while turn < limit:
        turn = turn + 1

        if new_number:
            n = 0
        else:
            n = numbers_last_seen_turn[last_number] - numbers_previously_seen_turn[n]

        if n in numbers_last_seen_turn:
            numbers_previously_seen_turn[n] = numbers_last_seen_turn[n]
            numbers_last_seen_turn[n] = turn
            new_number = False
        else:
            numbers_last_seen_turn[n] = turn
            new_number = True

        last_number = n
        #print(f"{turn:4} {n}")

    return n


def part2():
    return 0


#INPUT_FILE = 'example1.txt'
INPUT_FILE = 'input.txt'

input_numbers = parse_file(INPUT_FILE)

print(input_numbers)

print(f"Solution1: {parts(input_numbers,1)}")
print(f"Solution2: {parts(input_numbers,2)}")

