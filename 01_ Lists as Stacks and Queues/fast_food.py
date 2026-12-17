from collections import deque

quantity_of_food = int(input())
queue = deque([int(x) for x in input().split(" ")])
biggest_order = max(queue)
print(biggest_order)

while queue:
    if quantity_of_food >= queue[0]:
       quantity_of_food -= queue.popleft()
    else:
        break
    
if not queue:
   print("Orders completed")
else:
    print(f"Orders left: " + " ".join([str(x) for x in queue]))