from collections import deque

n = int(input())
pumps = deque()

for _ in range(n):
    petrol, distance = map(int, input().split())
    pumps.append([petrol, distance])

start_index = 0

while True:
    tank = 0
    is_valid = True

    for petrol, distance in pumps:
        tank += petrol
        tank -= distance

        if tank < 0:
            is_valid = False
            break

    if is_valid:
        print(start_index)
        break

    pumps.rotate(-1)
    start_index += 1