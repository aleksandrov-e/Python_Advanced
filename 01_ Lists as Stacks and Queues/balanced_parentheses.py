from collections import deque

seq = input()
openings = deque()
isValid = True

for ch in seq:
    if ch in '({[':
        openings.append(ch)
    elif not openings:
        isValid = False
        break
    else:
        if f"{openings.pop()}{ch}" not in '(){}[]':
            isValid = False
            break

if openings:
    isValid = False

if isValid:
    print("YES")
else:
    print("NO")