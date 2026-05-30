import random
import math
x = int(input("Enter the number of random points to generate hi lol: "))
count_inside_circle = 0
for _ in range(x):
    x_coord = random.uniform(-1, 1)
    y_coord = random.uniform(-1, 1)
    if math.sqrt(x_coord**2 + y_coord**2) <= 1:
        count_inside_circle += 1
pi_estimate = (count_inside_circle / x) * 4
print(f"Estimated value of pi: {pi_estimate}")
print("Im changing shit")
print("This is a part of the first commit")
print("This is a part of modification thingy idk")
print("testbranch ig")
print("fourth commit afte rdoing repo thing on gh as well")