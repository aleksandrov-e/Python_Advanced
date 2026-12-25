n, m = map(int, input().split())
matrix = [[int(x) for x in input().split()] for _ in range(n)]

command = input()

while command != "END":
    data = command.split()

    if len(data) != 5 or data[0] != "swap":
        print("Invalid input!")
        command = input()
        continue

    r1 = int(data[1])
    c1 = int(data[2])
    r2 = int(data[3])
    c2 = int(data[4])

    if 0 <= r1 < n and 0 <= r2 < n and \
       0 <= c1 < m and 0 <= c2 < m:

        matrix[r1][c1], matrix[r2][c2] = matrix[r2][c2], matrix[r1][c1]

        for row in matrix:
            print(" ".join(map(str, row)))

    else:
        print("Invalid input!")

    command = input()