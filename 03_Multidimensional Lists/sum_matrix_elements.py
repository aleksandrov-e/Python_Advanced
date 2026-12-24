r = int(input())
c = int(input())
matrix = []
for i in range(r):
    row = [int(x) for x in input().split(", ")]
    matrix.append(row)
matrix_sum = 0
for i in range(r):
    for j in range(c):
        matrix_sum += matrix[i][j]
     
print(matrix_sum)
 

    
 