import re


def parse_input(filename):
    with open(filename, 'r') as file:
        content = file.read().split('\n\n')

    workflows = {}
    for line in content[0].split('\n'):
        if not line:
            continue
        name, rules = re.match(r'(\w+)\{(.*)\}', line).groups()
        rules = rules.split(',')
        workflows[name] = rules

    parts = []
    for line in content[1].split('\n'):
        if not line:
            continue
        part = {}
        for attr in line[1:-1].split(','):
            key, value = attr.split('=')
            part[key] = int(value)
        parts.append(part)

    return workflows, parts


def evaluate_part(part, workflows):
    current_workflow = 'in'

    while True:
        rules = workflows[current_workflow]
        for rule in rules:
            if ':' in rule:
                condition, destination = rule.split(':')
                if eval(condition, {"__builtins__": None}, part):
                    if destination == 'A':
                        return True
                    elif destination == 'R':
                        return False
                    else:
                        current_workflow = destination
                        break
            else:
                if rule == 'A':
                    return True
                elif rule == 'R':
                    return False
                else:
                    current_workflow = rule
                    break


def main():
    workflows, parts = parse_input('input.txt')
    total = 0

    for part2 in parts:
        print(part2)
        if evaluate_part(part2, workflows):
            v2 = list(part2.values())
            for v in v2:
                total += v

    print(total)


if __name__ == "__main__":
    main()