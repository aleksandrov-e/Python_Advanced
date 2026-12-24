rows, cols = map(int, input().split())

for row in range(rows):
    for col in range(cols):
        first_last = chr(97 + row)
        middle = chr(97 + row + col)

        print(first_last + middle + first_last, end=" ")

    print()
     
 