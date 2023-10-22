import fileinput

lines = list(fileinput.input(files="input.txt"))

sets = list()
current_set = list()
for l in lines:
    s = l.strip()
    if len(s)==0:
        sets.append(current_set)
        current_set = list()
    else:
        print(s)
        current_set.append(int(s))

if len(current_set)>0:
    sets.append(current_set)

sum_sets = list(map(lambda s : sum(s),sets))
print(max(sum_sets))

sum_sets.sort(reverse=True)
print(sum(sum_sets[0:3]))

# last = None
#
# increasing = 0
#
# for n in numbers:
#     if last is not None and n > last:
#         increasing += 1
#     last = n
#
# print(increasing)
#
#
# def get_window(numbers):
#     for index2 in range(1, len(numbers) - 1):
#         yield numbers[index2 - 1] + numbers[index2] + numbers[index2 + 1]
#
#
# window = list(get_window(numbers))
# increasing = 0
# last = None
#
# for n in window:
#     if last is not None and n > last:
#         increasing += 1
#     last = n
#
# print(increasing)
