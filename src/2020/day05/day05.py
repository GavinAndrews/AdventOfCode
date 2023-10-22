import fileinput

lines = list(fileinput.input(files="input.txt"))

nums = list(map(lambda s: int(s.strip()
                              .replace("B", "1").replace("F", "0")
                              .replace("R", "1").replace("L", "0")
                              , base=2), lines))

smallest = min(nums)
largest = max(nums)
sum = sum(nums)

print(f"Largest {largest}")


def series_sum(n):
    return int((n * (n + 1)) / 2)


sum1 = series_sum(smallest - 1)
sum2 = series_sum(largest)
sum3 = sum2 - sum1
print(f"Missing Number is {sum3 - sum}")
