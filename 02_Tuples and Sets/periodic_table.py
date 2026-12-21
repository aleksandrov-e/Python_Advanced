n = int(input())
unique = set()
for _ in range(n):
    chemical = input().split(" ")
    for el in chemical:
        unique.add(el)
    
for el in unique:
    print(el)