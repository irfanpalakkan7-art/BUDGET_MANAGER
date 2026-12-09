import time

my_time = int(input("enter your time: "))
for x in reversed(range(0, my_time)):
 

 time.sleep(1)
 print(x)

print("time's up")