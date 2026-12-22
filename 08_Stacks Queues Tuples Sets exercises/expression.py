from collections import deque

expression = input().split()
numbers = deque()

for el in expression:
    if el not in ["*", "/", "-", "+"]:
        numbers.append(int(el))

    else:
        result = numbers.popleft()

        while numbers:
            num = numbers.popleft()

            if el == "+":
                result += num
            elif el == "-":
                result -= num
            elif el == "*":
                result *= num
            elif el == "/":
                result = result // num

        numbers.append(result)

print(numbers[0])