n, m = map(int, input().split())
matrix = [list(input()) for _ in range(n)]
commands = input()

player_row = 0
player_col = 0
bunny_coord = []

# Намираме играча и всички зайци
for i in range(n):
    for j in range(m):
        if matrix[i][j] == "P":
            player_row = i
            player_col = j
        elif matrix[i][j] == "B":
            bunny_coord.append((i, j))

won = False
dead = False

# Изпълняваме командите
for command in commands:

    if command == "L":
        new_player_row = player_row
        new_player_col = player_col - 1
    elif command == "R":
        new_player_row = player_row
        new_player_col = player_col + 1
    elif command == "U":
        new_player_row = player_row - 1
        new_player_col = player_col
    elif command == "D":
        new_player_row = player_row + 1
        new_player_col = player_col

    # Проверяваме дали играчът излиза от матрицата
    if not (0 <= new_player_row < n and 0 <= new_player_col < m):
        won = True

    else:
        # Преместваме играча
        player_row = new_player_row
        player_col = new_player_col

        if matrix[player_row][player_col] == "B":
            dead = True

        matrix[player_row][player_col] = "P"

    # Размножаваме зайците
    new_bunnies = []

    for row, col in bunny_coord:
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row = row + dr
            new_col = col + dc

            if 0 <= new_row < n and 0 <= new_col < m:
                new_bunnies.append((new_row, new_col))

    # Добавяме новите зайци
    bunny_coord.extend(new_bunnies)

    for row, col in new_bunnies:
        matrix[row][col] = "B"

    # Проверяваме дали заек е достигнал играча
    if (player_row, player_col) in bunny_coord:
        dead = True

    # Краят на играта е след размножаването на зайците
    if won or dead:
        break

# Отпечатваме финалната матрица
for row in matrix:
    print("".join(row))

if dead:
    print(f"dead: {player_row} {player_col}")
else:
    print(f"won: {player_row} {player_col}")