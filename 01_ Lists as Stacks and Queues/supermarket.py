from collections import deque
command = input()
line = deque()
while command != "End":
    if command != "Paid":
       line.append(command)
    if command == "Paid":
       while line:
           print(line.popleft())
    
    command = input()

print(f"{len(line)} people remaining.")