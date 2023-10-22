import fileinput

lines = list(fileinput.input(files="input.txt"))
lines = list(map(lambda l: l.strip(), lines))

width = len(lines[0])


def part1():
    gamma = 0
    epsilon = 0

    for i in range(0, width):
        gamma *= 2
        epsilon *= 2

        c_0 = 0
        c_1 = 0
        for l in lines:
            c = int(l[i])
            if c == 0:
                c_0 += 1
            elif c == 1:
                c_1 += 1

        print(c_0, c_1)
        if c_1 > c_0:
            gamma += 1

        if c_0 > c_1:
            epsilon += 1

    print(f"Gamma {gamma}, Epsilon {epsilon}, Answer {gamma*epsilon}")


#part1()

def part2(lines):


    def filter_lines(combo_lines2, most_common):
        c_0 = 0
        c_1 = 0
        for l,z in combo_lines2:
            c = l[0]
            if c == "0":
                c_0 += 1
            elif c == "1":
                c_1 += 1

        if most_common:
            if c_0 > c_1:
                keep = "0"
            else:
                keep = "1"
        else:
            if c_0 > c_1:
                keep = "1"
            else:
                keep = "0"

        print(f"0s = {c_0}, 1s = {c_1}, keep={keep}")
        lines3 = filter(lambda l : l[0][0] == keep, combo_lines2)
        lines4 = list(map(lambda l : [l[0][1:], l[1]], lines3))
        return lines4

    combo_lines = list(map(lambda l : [l,l], lines))
    while (len(combo_lines)>1):
        combo_lines = filter_lines(combo_lines, True)
        print(combo_lines)

    co2_scrubber = int(combo_lines[0][1],2)

    combo_lines = list(map(lambda l : [l,l], lines))
    while (len(combo_lines)>1):
        combo_lines = filter_lines(combo_lines, False)
        print(combo_lines)

    o2_scrubber =  int(combo_lines[0][1],2)

    print(co2_scrubber*o2_scrubber)


part2(lines)