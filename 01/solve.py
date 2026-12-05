from collections import Counter
import math

with open("input.txt", "r") as file:
    numbers = [int(line.strip()) for line in file]

top_3 = Counter(numbers).most_common(3)
top_3_nums = [num for num, count in top_3]

print(math.prod(top_3_nums))
