from collections import deque

chocolates = [int(x) for x in input().split(", ")]
cups_of_milk = deque(int(x) for x in input().split(", "))

chocolate_milkshakes = 0

while chocolates and cups_of_milk:
    last_choco = chocolates[-1]
    first_milk = cups_of_milk[0]

    if last_choco <= 0:
        chocolates.pop()
        continue

    if first_milk <= 0:
        cups_of_milk.popleft()
        continue

    if last_choco == first_milk:
        chocolate_milkshakes += 1
        chocolates.pop()
        cups_of_milk.popleft()
    else:
        cups_of_milk.rotate(-1)
        chocolates[-1] -= 5

    if chocolate_milkshakes == 5:
        break

if chocolate_milkshakes == 5:
    print("Great! You made all the chocolate milkshakes needed!")
else:
    print("Not enough milkshakes.")

if chocolates:
    print(f"Chocolate: {', '.join(map(str, chocolates))}")
else:
    print("Chocolate: empty")

if cups_of_milk:
    print(f"Milk: {', '.join(map(str, cups_of_milk))}")
else:
    print("Milk: empty")