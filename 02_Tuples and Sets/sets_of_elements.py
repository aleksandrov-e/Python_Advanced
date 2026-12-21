n, m = map(int, input().split())

first_set = set()
second_set = set()

for i in range(n + m):
    number = int(input())

    if i < n:
        first_set.add(number)
    else:
        second_set.add(number)

intersection = first_set.intersection(second_set)

for number in intersection:
    print(number)