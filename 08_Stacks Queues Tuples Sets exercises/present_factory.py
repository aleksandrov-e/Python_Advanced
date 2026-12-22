
from collections import deque

materials = [int(x) for x in input().split()]
magic_levels = deque(int(x) for x in input().split())

presents = {
    150: "Doll",
    250: "Wooden train",
    300: "Teddy bear",
    400: "Bicycle"
}

toys = {}

while materials and magic_levels:
    box = materials[-1]
    magic = magic_levels[0]

    if box == 0 or magic == 0:
        if box == 0:
            materials.pop()
        if magic == 0:
            magic_levels.popleft()
        continue

    result = box * magic

    if result in presents:
        toy = presents[result]

        if toy not in toys:
            toys[toy] = 0

        toys[toy] += 1
        materials.pop()
        magic_levels.popleft()

    elif result < 0:
        materials.pop()
        magic_levels.popleft()
        materials.append(box + magic)

    else:
        magic_levels.popleft()
        materials[-1] += 15

if ("Doll" in toys and "Wooden train" in toys) or \
        ("Teddy bear" in toys and "Bicycle" in toys):
    print("The presents are crafted! Merry Christmas!")
else:
    print("No presents this Christmas!")

if materials:
    print(f"Materials left: {', '.join(map(str, materials))}")

if magic_levels:
    print(f"Magic left: {', '.join(map(str, magic_levels))}")

for toy, count in sorted(toys.items()):
    print(f"{toy}: {count}")
