expression = list(input())
stack = []
for i in range(len(expression)):
    if expression[i] == "(":
        stack.append(i)
    elif expression[i] == ")":
        start_index = stack.pop()
        print("".join(expression[start_index:i+1]))
