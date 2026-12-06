with open("input.txt", "r") as file:
    grid = [list(line.strip()) for line in file]

h = len(grid)
w = len(grid[0])
total = 0

for r in range(h):
    for c in range(w):
        for k in range(1, min(h - r, w - c)):
            if (grid[r][c] == grid[r][c + k] == grid[r + k][c] == grid[r + k][c + k] == "#"):
                total += 1

print(total)