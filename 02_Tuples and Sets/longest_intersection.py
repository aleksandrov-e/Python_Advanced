n = int(input())
intersections = []

for _ in range(n):
    info = input().split("-")
    first_start, first_end = map(int, info[0].split(","))
    second_start, second_end = map(int, info[1].split(","))

    set_1 = set()
    set_2 = set()

    for i in range(first_start, first_end + 1):
        set_1.add(i)

    for i in range(second_start, second_end + 1):
        set_2.add(i)

    intersection = set_1.intersection(set_2)
    intersections.append(intersection)

biggest = intersections[0]

for intersect in intersections:
    if len(intersect) > len(biggest):
        biggest = intersect

print(f"Longest intersection is [{', '.join(map(str, sorted(biggest)))}] with length {len(biggest)}")
