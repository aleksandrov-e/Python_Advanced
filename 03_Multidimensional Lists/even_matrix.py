rows = int(input())
matrix = []
for _ in range(rows):
    row = [int(x) for x in input().split(", ")]
    matrix.append(row)

even_matrix = []

for i in range(rows):
    row = []
    for j in range(len(matrix[i])):
        if matrix[i][j] % 2 == 0:
          row.append(matrix[i][j])
    even_matrix.append(row)
     
print(even_matrix)


rows = int(input())
matrix = []

for _ in range(rows):
    row = [int(x) for x in input().split(", ")]
    matrix.append(row)

even_matrix = [[num for num in row if num % 2 == 0] for row in matrix]

print(even_matrix)
