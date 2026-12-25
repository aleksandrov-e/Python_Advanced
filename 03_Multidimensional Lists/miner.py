size = int(input())
commands = input().split(" ")
matrix = [[el for el in input().split(" ")] for _ in range(size)]
miner_row = 0
miner_col = 0
for i in range(size):
    for j in range(len(matrix[i])):
        if matrix[i][j] == "s":
          miner_row = i
          miner_col = j
          break
                  
for command in commands:
    if command == "up":
       new_row = miner_row - 1
       new_col = miner_col
    elif command == "down":
       new_row = miner_row + 1
       new_col = miner_col
    elif command == "left":
       new_row = miner_row
       new_col = miner_col - 1
    elif command == "right":
       new_row = miner_row
       new_col = miner_col + 1
    if 0 <= new_row < size and 0 <= new_col < size:
        next_posision = matrix[new_row][new_col]
        matrix[miner_row][miner_col] = "*"
        miner_row = new_row
        miner_col = new_col
        if next_posision == "c":
          matrix[new_row][new_col] = "*"
        elif next_posision == "e":
            print(f"Game is over! ({new_row},{new_col})")
            break
        if all("c" not in row for row in matrix):
           print(f"You collected all the coal ({new_row},{new_col})")
           break
c = 0
for row in matrix:
    for el in row:
        if el == "c":
            c += 1
print(f"{c} pieces of coal left. ({miner_row}, {miner_col})")