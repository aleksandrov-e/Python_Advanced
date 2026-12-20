from collections import deque

numbers = deque(map(int, input().split()))
target = int(input())

while numbers:
    first = numbers.popleft()

    for number in numbers:
        if first + number == target:
            print(f"{first} + {number} = {target}")
            numbers.remove(number)
            break