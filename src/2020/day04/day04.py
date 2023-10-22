import fileinput
import re

lines = list(fileinput.input(files="input.txt"))


# lines = list(fileinput.input(files="example2.txt"))
# lines = list(fileinput.input(files="example1.txt"))


def get_chunk():
    stuff = ""
    for line in lines:
        stuff = stuff + " " + line.strip()
        if line == "\n":
            yield (stuff.strip())
            stuff = ""
    if len(stuff) > 0:
        yield (stuff.strip())


def parts(chunk):
    bits = chunk.split(' ')
    for bit in bits:
        sub_bits = bit.split(':')
        yield sub_bits[0], sub_bits[1]


required = [("byr", "Birth Year"),
            ("iyr", "Issue Year"),
            ("eyr", "Expiration Year"),
            ("hgt", "Height"),
            ("hcl", "Hair Color"),
            ("ecl", "Eye Color"),
            ("pid", "Passport ID"),
            #            ("cid", "Country ID")
            ]

required_fields = list(map(lambda x: x[0], required))


def solve(part):
    good_count = 0

    for passport in get_chunk():
        # print(f"Passport {passport}")

        passport_parts = {}
        for p in parts(passport):
            passport_parts[p[0]] = p[1]

        fields_present = list(map(lambda x: x[0], parts(passport)))

        missing_fields = []
        bad_fields = []

        for req in required_fields:
            is_bad = False
            if req not in passport_parts.keys():
                missing_fields.append(req)
                break

            if req == 'byr':
                s = passport_parts[req]
                if not re.match(r"^[0-9]{4}$", s):
                    is_bad = True
                else:
                    n = int(s)
                    if (n < 1920) or (n > 2002):
                        is_bad = True

            if req == 'iyr':
                s = passport_parts[req]
                if not re.match(r"^[0-9]{4}$", s):
                    is_bad = True
                else:
                    n = int(s)
                    if (n < 2010) or (n > 2020):
                        is_bad = True

            if req == 'eyr':
                s = passport_parts[req]
                if not re.match(r"^[0-9]{4}$", s):
                    is_bad = True
                else:
                    n = int(s)
                    if (n < 2020) or (n > 2030):
                        is_bad = True

            if req == 'hgt':
                s = passport_parts[req]
                if s[-2:] == "cm":
                    n = int(s[:-2])
                    if n < 150 or n > 193:
                        is_bad = True
                elif s[-2:] == "in":
                    n = int(s[:-2])
                    if n < 59 or n > 76:
                        is_bad = True
                else:
                    is_bad = True

            if req == 'hcl':
                s = passport_parts[req]
                if not re.match(r"^#[0-9a-f]{6}$", s):
                    is_bad = True

            if req == 'ecl':
                s = passport_parts[req]
                if s not in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]:
                    is_bad = True

            if req == 'pid':
                s = passport_parts[req]
                if not re.match(r"^[0-9]{9}$", s):
                    is_bad = True

            if is_bad:
                bad_fields.append(req)
                # print(f"Bad Field: {req} {passport_parts[req]}")

        if len(missing_fields) == 0 and (len(bad_fields) == 0 or part == 1):
            good_count = good_count + 1
    return good_count


print(solve(1))
print(solve(2))
