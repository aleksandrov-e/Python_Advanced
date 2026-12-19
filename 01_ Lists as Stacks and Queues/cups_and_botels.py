from collections import deque

cup_capacity = deque(map(int, input().split()))
bottle_capacity = list(map(int, input().split()))

wasted_water = 0

while cup_capacity and bottle_capacity:
    current_last_bottle = bottle_capacity.pop()
    current_first_cup = cup_capacity[0]

    if current_first_cup > current_last_bottle:
        cup_capacity[0] -= current_last_bottle

    else:
        wasted_water += current_last_bottle - current_first_cup
        cup_capacity.popleft()

if cup_capacity:
    print(f"Cups: {' '.join(map(str, cup_capacity))}")
else:
    print(f"Bottles: {' '.join(map(str, bottle_capacity[::-1]))}")

print(f"Wasted litters of water: {wasted_water}.")