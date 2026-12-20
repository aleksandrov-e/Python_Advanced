
guests = int(input())

regular = set()
vip = set()

for _ in range(guests):
    guest = input()

    if guest[0].isdigit():
        vip.add(guest)
    else:
        regular.add(guest)

while True:
    guest = input()

    if guest == "END":
        break

    if guest in vip:
        vip.remove(guest)
    elif guest in regular:
        regular.remove(guest)

sorted_vip = sorted(vip)
sorted_regular = sorted(regular)

print(len(vip) + len(regular))

for guest in sorted_vip:
    print(guest)

for guest in sorted_regular:
    print(guest)
