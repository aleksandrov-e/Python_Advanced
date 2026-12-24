
n = int(input())
matrix = []

for _ in range(n):
    row = [symbol for symbol in input()]
    matrix.append(row)

searched = input()
found = False

for i in range(n):
    for j in range(len(matrix[i])):
        if matrix[i][j] == searched:
            print(f"({i}, {j})")
            found = True
            break

    if found:
        break

if not found:
    print(f"{searched} does not occur in the matrix")
