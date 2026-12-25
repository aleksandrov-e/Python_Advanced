n, m = map(int, input().split())
snake = input()

matrix = [[0 for _ in range(m)] for _ in range(n)]
index = 0

for i in range(n):
    if i % 2 == 0:
        for col in range(m):
            matrix[i][col] = snake[index % len(snake)]
            index += 1
    else:
        for col in range(m - 1, -1, -1):
            matrix[i][col] = snake[index % len(snake)]
            index += 1

for row in matrix:
    print("".join(row))