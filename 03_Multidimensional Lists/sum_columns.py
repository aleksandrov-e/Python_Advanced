r, c = [int(x) for x in input().split(", ")]
matrix = []
for _ in range(r):
    row = [int(x) for x in input().split(" ")]
    matrix.append(row)

for i in range(c):
    column_sum = 0
    for j in range(r):
        column_sum += matrix[j][i]
    print(column_sum)
    
    
     
    
    

        

        
     
 
 
