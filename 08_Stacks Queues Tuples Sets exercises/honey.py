
from collections import deque

bees = deque(int(x) for x in input().split())
nectar = [int(x) for x in input().split()]
symbols = deque(input().split())

total_nectar = 0

while bees and nectar and symbols:
    first_bee = bees[0]
    last_nectar = nectar[-1]

    if last_nectar >= first_bee:
        first_symbol = symbols[0]

        if first_symbol == "+":
            honey_made = first_bee + last_nectar
        elif first_symbol == "-":
            honey_made = first_bee - last_nectar
        elif first_symbol == "*":
            honey_made = first_bee * last_nectar
        elif first_symbol == "/":
            honey_made = first_bee / last_nectar

        total_nectar += abs(honey_made)

        bees.popleft()
        nectar.pop()
        symbols.popleft()

    else:
        nectar.pop()
        continue

print(f"Total honey made: {total_nectar}")
if bees:
    print(f"Bees left: {", ".join(map(str,bees))}")
if nectar:
   print(f"Nectar left: {", ".join(map(str,nectar))}") 