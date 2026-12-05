from collections import Counter
import math

with open("input.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

bottom_3 = Counter(numbers).most_common()[:-4:-1]
bottom_3_nums = [num for num, count in bottom_3]

print(math.prod(bottom_3_nums))
