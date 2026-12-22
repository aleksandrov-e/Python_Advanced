first = set(map(int, input().split()))
second = set(map(int, input().split()))

n = int(input())

for _ in range(n):
    command = input().split()

    if command[0] == "Add" and command[1] == "First":
        for i in range(2, len(command)):
            num = int(command[i])
            first.add(num)

    elif command[0] == "Add" and command[1] == "Second":
        for i in range(2, len(command)):
            num = int(command[i])
            second.add(num)

    elif command[0] == "Remove" and command[1] == "First":
        for i in range(2, len(command)):
            num = int(command[i])
            first.discard(num)

    elif command[0] == "Remove" and command[1] == "Second":
        for i in range(2, len(command)):
            num = int(command[i])
            second.discard(num)

    elif command[0] == "Check" and command[1] == "Subset":
        if first.issubset(second) or second.issubset(first):
            print("True")
        else:
            print("False")

print(", ".join(map(str, sorted(first))))
print(", ".join(map(str, sorted(second))))