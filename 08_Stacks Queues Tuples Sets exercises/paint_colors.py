
from collections import deque

string = deque(input().split())

main_colors = ["red", "yellow", "blue"]
secondary_colors = {
    "orange": ["red", "yellow"],
    "purple": ["red", "blue"],
    "green": ["yellow", "blue"]
}

all_colors = main_colors + list(secondary_colors.keys())
colors = []

while string:
    first = string[0]
    last = string[-1]

    if len(string) == 1:
        result = first
    else:
        result = first + last

    if result in all_colors:
        colors.append(result)
        string.popleft()

        if string:
            string.pop()

    else:
        first = first[:-1]
        last = last[:-1]

        if len(string) > 1:
            string.pop()

        string.popleft()

        middle = len(string) // 2

        if len(string) % 2 != 0:
            middle += 1

        if first:
            string.insert(middle, first)

        if last:
            string.insert(middle + 1, last)

for color in secondary_colors:
    if color in colors:
        needed_colors = secondary_colors[color]

        if not all(c in colors for c in needed_colors):
            colors.remove(color)

print(colors)