text = input()
stack = []
for char in text:
    stack.append(char)
while stack:
    print(stack.pop(), end="")


