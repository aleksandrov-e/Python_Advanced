from collections import deque
quantity_of_water = int(input())
people = deque()
while True:
    command = input()
    if command == "Start":
        break
    people.append(command)

command = input()
while command != "End":
    if len(command) == 1:
       command = int(command)
       if quantity_of_water >= command:
          current_person = people.popleft()
          print(f"{current_person} got water")
          quantity_of_water -= command
       else:
           current_person = people.popleft()
           print(f"{current_person} must wait" )
    else:
        command = command.split(" ")
        refill = command[0]
        liters = int(command[1])
        quantity_of_water += liters
    
    command = input()

print(f"{quantity_of_water} liters left")