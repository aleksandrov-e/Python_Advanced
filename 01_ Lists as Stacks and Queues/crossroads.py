from collections import deque

green_light_duration = int(input())
free_window_duration = int(input())

cars_passed = 0
queue = deque()

command = input()

while command != "END":
    if command != "green":
        queue.append(command)
    else:
        green_time = green_light_duration

        while queue and green_time > 0:
            car = queue.popleft()

            if len(car) <= green_time + free_window_duration:
                green_time -= len(car)
                cars_passed += 1
            else:
                character_index = green_time + free_window_duration
                print("A crash happened!")
                print(f"{car} was hit at {car[character_index]}.")
                exit()

    command = input()

print("Everyone is safe.")
print(f"{cars_passed} total cars passed the crossroads.")