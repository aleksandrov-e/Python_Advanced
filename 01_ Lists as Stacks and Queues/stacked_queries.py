stack = []
n = int(input())

for item in range(n):
    command = input()
    if command.startswith("1"):
        command = command.split(" ")
        num = int(command[1])
        stack.append(num)
    elif command == "2":
        stack.pop()
    elif command == "3":
        max_num = max(stack)
        print(max_num)
    elif command == "4":
        min_num = min(stack)
        print(min_num)


while stack:
    last_num = stack.pop()
    if not stack:
        print(last_num, end=' ')
    else:
         print(last_num, end=', ')