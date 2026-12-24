n, m = [int(x) for x in input().split(", ")]
matrix = []
for _ in range(n):
    row = [int(x) for x in input().split(", ")]
    matrix.append(row)

max_sum = float("-inf")
best_matrix = []
for i in range(n - 1):
    for j in range(m - 1):
        current_sum = 0

        current_sum += (
            matrix[i][j] + matrix[i][j + 1] + matrix[i + 1][j] + matrix[i + 1][j + 1]
        )

        if current_sum > max_sum:
            max_sum = current_sum
            best_matrix = [
                [matrix[i][j], matrix[i][j + 1]],
                [matrix[i + 1][j], matrix[i + 1][j + 1]],
            ]

for row in best_matrix:
    print(" ".join(map(str,row)))
print(max_sum)
