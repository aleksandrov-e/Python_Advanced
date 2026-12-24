rows = int(input())
matrix = []
for _ in range(rows):
    row = [int(x) for x in input().split(", ")]
    matrix.append(row)

flatted = []
for i in range(rows):
    row = matrix[i]
    for num in row:
        flatted.append(num)
print(flatted)
     
 
     
  