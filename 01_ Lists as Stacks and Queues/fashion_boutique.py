stack = [int(x) for x in input().split(" ")]
rack_capacity = int(input())
rack_counter = 1
sum_values = 0
while stack:
    last_cloth = stack.pop()
    sum_values += last_cloth
    if sum_values > rack_capacity:
       rack_counter += 1
       sum_values = last_cloth

print(rack_counter)