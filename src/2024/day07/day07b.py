import itertools

with open('input.txt') as file:
    data = []
    for line in file:
        parts = line.split(':')
        key = int(parts[0].strip())
        values = list(map(int, parts[1].strip().split()))
        data.append((key, values))

operators = ['*', '+', '|']

def solve(value, args):
    operator_combinations = list(itertools.product(operators, repeat=len(args) - 1))
    for combination in operator_combinations:
        sum = args[0]
        for i in range(len(combination)):
            operator = combination[i]
            arg = args[i + 1]
            if operator == '+':
                sum += arg
            elif operator == '*':
                sum *= arg
            elif operator == '|':
                sum = int(str(sum) + str(arg))
        if sum == value:
            return True
    return False

good = 0
total = 0
for value, args in data:
    # print(value, args)
    result = solve(value, args)
    if result:
        good += 1
        total += value

print(f"total={total}, good={good}")


