parking = set()
n = int(input())
for _ in range(n):
    command = input().split(", ")
    direction,car_number = command
    if direction == "IN":
      parking.add(car_number)
    elif direction == "OUT":
      parking.remove(car_number)
      
if len(parking) == 0:
  print("Parking lot is empty")
else:
    for car in parking:
        print(car)
        