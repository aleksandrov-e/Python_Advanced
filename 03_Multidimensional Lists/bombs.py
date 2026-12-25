n = int(input())
matrix = [[int(x) for x in input().split()] for _ in range(n)]

bomb_input = input().split()
bombs = [tuple(map(int, bomb.split(","))) for bomb in bomb_input]

for row, col in bombs:
    if matrix[row][col] <= 0:
        continue

    bomb_value = matrix[row][col]

    for r in range(row - 1, row + 2):
        for c in range(col - 1, col + 2):

            if 0 <= r < n and 0 <= c < n:
                if r == row and c == col:
                    continue

                matrix[r][c] -= bomb_value

    matrix[row][col] = 0

alive_cells = 0
sum_of_cells = 0

for row in matrix:
    for cell in row:
        if cell > 0:
            alive_cells += 1
            sum_of_cells += cell

print(f"Alive cells: {alive_cells}")
print(f"Sum: {sum_of_cells}")

for row in matrix:
    print(" ".join(map(str, row)))