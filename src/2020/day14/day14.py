import re

lines = []


def parse_file(fname):
    with open(fname) as fp:
        for cnt, line in enumerate(fp):
            lines.append(line.strip())


def part1():
    memory = {}
    current_and_mask = 0
    current_or_mask = 0
    for line in lines:
        if line[0:4] == "mask":
            #print("mask")
            line = line[7:]
            #print(line)
            and_value = 0
            or_value = 0
            for index in range(0, len(line)):
                char = line[index]
                and_value = and_value << 1
                or_value = or_value << 1
                if char == "X":
                    and_value = and_value | 1
                elif char == "1":
                    and_value = and_value | 1
                    or_value = or_value | 1
            # print(f"{and_value:b} {or_value:b}")
            current_and_mask = and_value
            current_or_mask = or_value
        else:
            # print (line)
            z = re.match("mem\[(\d+)] = (\d+)", line)
            parts = list(map(lambda s: int(s), z.groups()))
            # print(parts)
            memory[parts[0]] = (parts[1] & current_and_mask) | current_or_mask
    #print(memory)
    solution = sum(memory.values())
    #print(solution)
    return solution


def part2():
    memory = {}
    current_or_mask = 0
    mask_bits = []
    for line in lines:
        if line[0:4] == "mask":
            #print("mask")
            line = line[7:]
            #print(line)
            and_value = 0
            or_value = 0
            current_bit = -1
            mask_bits = []
            for index in range(0, len(line)):
                char = line[index]
                current_bit = current_bit + 1
                and_value = and_value << 1
                or_value = or_value << 1
                if char == "X":
                    mask_bits.append(len(line) - 1 - current_bit)
                    and_value = and_value | 0
                    or_value = or_value | 0
                elif char == "1":
                    or_value = or_value | 1
                else: # 0
                    and_value = and_value | 1
                    or_value = or_value | 0
            #print(f"{and_value:b} {or_value:b} {mask_bits}")
            current_and_mask = and_value
            current_or_mask = or_value
        else:
            # print (line)
            z = re.match("mem\[(\d+)] = (\d+)", line)
            parts = list(map(lambda s: int(s), z.groups()))
            # print(parts)
            if len(mask_bits) == 0:
                memory[(parts[0] & current_and_mask) | current_or_mask] = parts[1]
            else:
                #print(f"Addr1: {parts[0]}")
                #print(f"Addr2: {parts[0]:036b}")
                #print(f"Addr3: {(parts[0] & current_and_mask) | current_or_mask:036b}")
                for index in range(0, 2 ** (len(mask_bits))):
                    addr = (parts[0] & current_and_mask) | current_or_mask
                    v = index
                    for b in mask_bits:
                        v2 = v & 1
                        if v2 == 1:
                            addr = addr | 2**b
                        v = v >> 1
                    #print(f"Write: {addr:036b} {parts[1]} {addr} {index}")
                    memory[addr] = parts[1]

        #print(memory)
    solution = sum(memory.values())
    return solution


#INPUT_FILE = 'example2.txt'
INPUT_FILE = 'input.txt'

parse_file(INPUT_FILE)

print(part1())
print(part2())
