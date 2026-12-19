from collections import deque
bullet_price = int(input())
gun_barrel_size = int(input())
bullets = [int(x) for x in input().split(" ")]
locks = deque([int(x) for x in input().split(" ")])
value_intelligence = int(input())
cost = 0
currently_used_bullets = 0
while bullets:
    lock_index = 0
    bullet = bullets.pop()
    cost += bullet_price
    if locks[lock_index] >= bullet:
      locks.popleft()
      print("Bang")
    else:
        print("Ping")
    currently_used_bullets += 1
    if currently_used_bullets == gun_barrel_size and bullets:
        currently_used_bullets = 0
        print("Reloading!")
      
    if not locks:
      print(f"{len(bullets)} bullets left. Earned ${value_intelligence - cost}")
      exit() 
       

if locks:
    print(f"Couldn't get through. Locks left: {len(locks)}")