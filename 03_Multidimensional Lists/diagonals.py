rows = int(input())
matrix = [[int(x) for x in input().split(", ")] for _ in range(rows)]

main_diagonal = []
for i in range(rows):
    main_diagonal.append(matrix[i][i])
print(sum(main_diagonal))
secondary_diagonal = []
for i in range(rows):
    secondary_diagonal.append(matrix[i][rows - 1 - i])
print(sum(secondary_diagonal))             