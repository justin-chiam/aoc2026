with open("input.txt", "r") as file:
    grid = [line.strip() for line in file]

trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}

total = 0
for r1, c1 in trees:
    for r2, c2 in trees:
        dr, dc = r2 - r1, c2 - c1
        if dc > 0 and dr >= 0:
            if (r2 + dc, c2 - dr) in trees and (r1 + dc, c1 - dr) in trees:
                total += 1

print(total)