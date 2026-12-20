INPUT_FILE = 'input.txt'

def calculateFuelPart1(mass):
    fuelRequired = max(int(mass/3)-2, 0)
    return fuelRequired

def calculateFuelPart2(mass):
    fuelRequired = max(int(mass/3)-2, 0)
    # print("FR: {0} {1}".format(mass, fuelRequired))
    totalFuelRequired = fuelRequired
    if (fuelRequired > 0):
        totalFuelRequired = totalFuelRequired + calculateFuelPart2(fuelRequired)
    # print("TFR: {0} {1}".format(mass, totalFuelRequired))
    return totalFuelRequired

def part1(filename):

    lines = []

    with open(filename) as fp:
       for cnt, line in enumerate(fp):
           line = line.strip()
           lines.append(line)

    int_list = list(map(int, lines))
    int_list2 = list(map(lambda x : calculateFuelPart1(x), int_list))

    # print (int_list)
    # print (int_list2)
    return sum(int_list2)

def part2(filename):

    lines = []

    with open(filename) as fp:
       for cnt, line in enumerate(fp):
           line = line.strip()
           lines.append(line)


    int_list = list(map(int, lines))
    int_list2 = list(map(lambda x : calculateFuelPart2(x), int_list))

    return sum(int_list2)

if __name__ == '__main__':
    # the puzzle's examples (test.txt holds the four masses)
    assert [calculateFuelPart1(m) for m in (12, 14, 1969, 100756)] == [2, 2, 654, 33583]
    assert [calculateFuelPart2(m) for m in (14, 1969, 100756)] == [2, 966, 50346]
    print(f"Part 1: {part1(INPUT_FILE)}")
    print(f"Part 2: {part2(INPUT_FILE)}")